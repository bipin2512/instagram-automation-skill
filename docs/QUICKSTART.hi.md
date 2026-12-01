# आसान सेटअप — Hindi / Hinglish
**Instagram = दुकान, Meta token = अनुमति की चाबी, GitHub Actions = समय पर काम करने वाला कर्मचारी।**

1. Instagram को Professional (Business/Creator) account बनाएं। [Meta Developers](https://developers.facebook.com/apps/) में app बनाएं।
2. Meta में सही login method चुनें। Instagram Login में Instagram User token चाहिए (`instagram_business_basic`, `instagram_business_content_publish`); tester invitation मिले तो accept करें। Facebook Login में Instagram को Facebook Page से link करें, business/system user को सही assets और content permissions दें। `instagram_basic`, `instagram_content_publish`, `pages_read_engagement` सामान्य permissions हैं; setup के अनुसार अतिरिक्त permissions या Page token चाहिए हो सकता है। App Review भी लागू हो सकता है। कोई random redirect URL न डालें।
3. अपने account का numeric Instagram ID और सही access token लें। App ID या Configuration ID को Instagram ID न समझें। Token/password किसी chat या screenshot में न भेजें।
4. अपने GitHub repository में files upload करें (hidden `.github` folder भी)। Settings → Secrets and variables → Actions खोलें। Repository Secrets में `IG_USER_ID` और `IG_ACCESS_TOKEN` डालें। Variables में `IG_API_MODE` = `facebook` या `instagram`, `IG_API_VERSION` = Meta का supported version, `IG_EXPECTED_USERNAME` = अपना username बिना @, `ENABLE_PUBLISHING` = `false` डालें।
5. Actions → Verify Instagram connection → Run workflow दबाएं। हरा निशान मतलब account और quota endpoint का test pass; इसका मतलब post publish हो गई नहीं है। लाल निशान आए तो error खोलें, सिर्फ error का सुरक्षित screenshot भेजें।
6. अपनी original Reel या photo को public HTTPS media host पर रखें। `examples/queue.example.json` का format लेकर `queue.json` में असली media URL, caption और अलग ID डालें। Review होने पर ही `approved: true` करें। News के लिए तारीख और source verify करें।
7. Instagram scheduled publishing workflow में Run workflow दबाएं, photo/reel चुनें, publish checkbox खाली रखें। Preview सही हो तो live posting की अनुमति देकर `ENABLE_PUBLISHING=true` करें और manual run में publish tick करें। यह scheduled posting भी शुरू कर सकता है, इसलिए queue में approved content ही रखें।
8. Instagram खोलकर पहली post देखें और GitHub `state.json` में published record check करें। इसके बाद रोज अगला approved content publish हो सकता है। समय Dubai के अनुसार दोपहर 12:15 photo और शाम 7:15 Reel है। News अपने-आप खोजने या वीडियो बनाने का engine इस starter में नहीं है।
9. रोकना हो तो variable `false` करें और active runs cancel करें। Token expire/revoke हो तो नया token अपने GitHub secret में save करें। Pending publish हो तो पहले Instagram पर check करें, record को बिना जांच delete न करें।

**ChatGPT में use:** SKILL.md upload करके लिखें: “मेरे Instagram को इस skill के अनुसार automate करो, आसान Hindi में guide करो, और available GitHub connector से काम करो।” Connector और Meta authorization आपको स्वयं देना होगा।

विस्तृत English guide: [QUICKSTART.en.md](QUICKSTART.en.md) · [Error solutions](TROUBLESHOOTING.md).
