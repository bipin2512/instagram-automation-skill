import os, unittest
from unittest.mock import patch, Mock
from scripts.publisher import Graph, PublishError, validate, choose, fingerprint
ITEM={'id':'one','type':'reel','url':'https://example.com/a.mp4','caption':'Example','approved':True}
ENV={'IG_API_MODE':'facebook','IG_API_VERSION':'v99.0','IG_USER_ID':'123','IG_EXPECTED_USERNAME':'example','IG_ACCESS_TOKEN':'mock-only'}
class Tests(unittest.TestCase):
    def test_queue(self): self.assertEqual(validate([ITEM]),[ITEM])
    def test_duplicate(self):
        with self.assertRaises(PublishError): validate([ITEM,ITEM])
    def test_approval(self): self.assertIsNone(choose([dict(ITEM,approved=False)],{},'reel'))
    def test_used_id(self): self.assertIsNone(choose([ITEM],{'one':{'status':'published'}},'reel'))
    def test_used_url(self): self.assertIsNone(choose([ITEM],{'other':{'status':'published','media_hash':fingerprint(ITEM)}},'reel'))
    def test_pending(self):
        with self.assertRaises(PublishError): choose([ITEM],{'other':{'status':'pending_publish'}},'reel')
    def test_url(self):
        with self.assertRaises(PublishError): validate([dict(ITEM,url='http://example.com/a')])
    @patch.dict(os.environ,ENV,clear=True)
    def test_host(self): self.assertEqual(Graph().base,'https://graph.facebook.com/v99.0')
    @patch.dict(os.environ,dict(ENV,IG_API_MODE='instagram'),clear=True)
    def test_instagram_host(self): self.assertEqual(Graph().base,'https://graph.instagram.com/v99.0')
    @patch.dict(os.environ,ENV,clear=True)
    def test_wrong_account(self):
        g=Graph();g.call=Mock(return_value={'id':'123','username':'other'})
        with self.assertRaises(PublishError): g.verify()
    @patch.dict(os.environ,ENV,clear=True)
    def test_publish_order(self):
        g=Graph();g.call=Mock(side_effect=[{'id':'container'},{'status_code':'FINISHED'},{'id':'media'}]);saved=[]
        def save(record): saved.append(dict(record))
        g.publish(ITEM,save);self.assertEqual([v['status'] for v in saved],['pending_publish','published'])
    @patch.dict(os.environ,ENV,clear=True)
    def test_save_failure_stops_publish(self):
        g=Graph();g.call=Mock(side_effect=[{'id':'container'},{'status_code':'FINISHED'}]);save=Mock(side_effect=RuntimeError('disk'))
        with self.assertRaises(RuntimeError): g.publish(ITEM,save)
        self.assertEqual(g.call.call_count,2)
if __name__=='__main__': unittest.main()
