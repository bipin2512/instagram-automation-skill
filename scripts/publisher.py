"""Official Meta API client; no browser login, no raw secrets in logs."""
import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path
from urllib.parse import urlsplit
import requests

ROOT = Path(__file__).resolve().parents[1]
QUEUE = ROOT / 'queue.json'
STATE = ROOT / 'state.json'
class PublishError(RuntimeError): pass

def load(path):
    return json.loads(path.read_text(encoding='utf-8'))

def validate(items):
    if not isinstance(items, list): raise PublishError('Queue must be a list.')
    ids = set()
    for x in items:
        if not isinstance(x, dict): raise PublishError('Invalid queue entry.')
        key = x.get('id', '')
        if not isinstance(key, str) or not re.fullmatch(r'[A-Za-z0-9_-]{1,80}', key) or key in ids: raise PublishError('Invalid or duplicate queue ID.')
        ids.add(key)
        if x.get('type') not in ('photo','reel'): raise PublishError('Invalid media type.')
        if not isinstance(x.get('approved'), bool): raise PublishError('approved must be true or false.')
        if not isinstance(x.get('caption'), str) or len(x['caption']) > 2200: raise PublishError('Invalid caption.')
        url = urlsplit(x.get('url',''))
        if url.scheme != 'https' or not url.hostname or url.username or url.password or url.query or url.fragment: raise PublishError('Use a public HTTPS media URL without credentials or query strings.')
    return items

def fingerprint(x):
    return hashlib.sha256(x['url'].encode()).hexdigest()

def choose(items, ledger, kind):
    if any(v.get('status') == 'pending_publish' for v in ledger.values()): raise PublishError('Previous upload uncertain. Reconcile state.json before continuing.')
    used = {v.get('media_hash') for v in ledger.values()}
    return next((x for x in items if x['approved'] and x['type']==kind and x['id'] not in ledger and fingerprint(x) not in used), None)

class Graph:
    def __init__(self):
        mode=os.getenv('IG_API_MODE','').strip().lower()
        hosts={'facebook':'graph.facebook.com','instagram':'graph.instagram.com'}
        if mode not in hosts: raise PublishError('Set IG_API_MODE to facebook or instagram.')
        self.account=os.getenv('IG_USER_ID','').strip()
        token=os.getenv('IG_ACCESS_TOKEN','').strip()
        version=os.getenv('IG_API_VERSION','').strip()
        self.username=os.getenv('IG_EXPECTED_USERNAME','').strip().lower().lstrip('@')
        if not self.account.isdigit() or not token or not re.fullmatch(r'v\d+\.\d+',version) or not re.fullmatch(r'[a-z0-9_.]{1,30}',self.username): raise PublishError('Missing or invalid ID, token, API version or expected username.')
        self.base=f'https://{hosts[mode]}/{version}'
        self.headers={'Authorization':'Bearer '+token}
    def call(self, method, path, **kwargs):
        try:
            r=requests.request(method, self.base+'/'+path, headers=self.headers, timeout=60, allow_redirects=False, **kwargs)
        except requests.RequestException:
            raise PublishError('Network failure. Check connectivity; do not blindly retry publishing.') from None
        try: data=r.json()
        except ValueError: raise PublishError(f'Meta HTTP {r.status_code}: invalid response.') from None
        if not r.ok or 'error' in data:
            e=data.get('error',{}); code=e.get('code'); sub=e.get('error_subcode')
            safe=lambda n: str(n) if isinstance(n,int) else 'unknown'
            raise PublishError(f'Meta HTTP {r.status_code}; code {safe(code)}; subcode {safe(sub)}. See troubleshooting guide.')
        return data
    def verify(self):
        p=self.call('GET',self.account,params={'fields':'id,username'})
        if str(p.get('id'))!=self.account or p.get('username','').lower()!=self.username: raise PublishError('Account mismatch. Posting blocked.')
        self.call('GET',self.account+'/content_publishing_limit',params={'fields':'quota_usage,config'})
        print('Account identity and quota endpoint verified. Live upload not yet proven.')
    def publish(self, item, save):
        payload={'caption':item['caption']}
        payload.update({'media_type':'REELS','video_url':item['url']} if item['type']=='reel' else {'image_url':item['url']})
        container=self.call('POST',self.account+'/media',data=payload)['id']
        for _ in range(40):
            status=self.call('GET',container,params={'fields':'status_code'})['status_code']
            if status=='FINISHED': break
            if status in ('ERROR','EXPIRED'): raise PublishError('Media container failed or expired.')
            time.sleep(15)
        else: raise PublishError('Media processing timed out.')
        record={'status':'pending_publish','container':container,'media_hash':fingerprint(item)}
        save(record) # durable BEFORE public side effect
        media=self.call('POST',self.account+'/media_publish',data={'creation_id':container})['id']
        record.update(status='published',media_id=media)
        save(record)
        print('Meta accepted publication; media ID:',media)

def save_record(ledger,key,record):
    ledger[key]=dict(record)
    temp=STATE.with_suffix('.tmp')
    temp.write_text(json.dumps(ledger,indent=2)+'\n',encoding='utf-8'); temp.replace(STATE)
    subprocess.run(['git','add','state.json'],cwd=ROOT,check=True)
    subprocess.run(['git','commit','-m','Update publishing ledger'],cwd=ROOT,check=True)
    subprocess.run(['git','push','origin','HEAD'],cwd=ROOT,check=True)

def main():
    p=argparse.ArgumentParser();p.add_argument('command',choices=['preview','verify','publish']);p.add_argument('--kind',choices=['photo','reel'],default='reel');a=p.parse_args()
    if a.command=='verify': Graph().verify();return
    items=validate(load(QUEUE));ledger=load(STATE);item=choose(items,ledger,a.kind)
    if item is None: print('No eligible approved item. Nothing posted.');return
    if a.command=='preview': print('Next approved item:',item['id'],'|',item['type'],'\n',item['caption']);return
    if os.getenv('ENABLE_PUBLISHING','').lower()!='true' or os.getenv('GITHUB_ACTIONS')!='true': raise PublishError('Live publishing requires enabled GitHub workflow.')
    g=Graph();g.verify();g.publish(item,lambda r:save_record(ledger,item['id'],r))
if __name__=='__main__':
    try: main()
    except (PublishError,ValueError,KeyError,TypeError,subprocess.CalledProcessError):
        # Avoid printing unexpected input/response or token-bearing tracebacks.
        e=sys.exc_info()[1];sys.exit(str(e) if isinstance(e,PublishError) else 'Invalid data or Git operation failed. Inspect configuration and ledger.')
