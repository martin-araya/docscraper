---
title: पर्यावरण-अनुकूल दस्तावेज़ | Starlight
source_url: https://starlight.astro.build/hi/environmental-impact
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:03.635085Z'
content_hash: 03eb7215f9a10c623f892f98fc8dbee05fc532cf0ab3fb159cd852221aece020
breadcrumbs: []
parent: null
order: 218
license: null
---

# पर्यावरण-अनुकूल दस्तावेज़ <a id="_top"></a>

वेब उद्योग के जलवायु प्रभाव का अनुमान वैश्विक कार्बन उत्सर्जन के [2%](https://www.sciencefocus.com/science/what-is-the-carbon-footprint-of-the-internet/) से [4% के बीच](https://www.bbc.com/future/article/20200305-why-your-internet-habits-are-not-as-clean-as-you-think) है, जो लगभग एयरलाइन उद्योग के उत्सर्जन के बराबर है।
किसी वेबसाइट के पारिस्थितिक प्रभाव की गणना करने में कई जटिल कारक होते हैं, लेकिन इस मार्गदर्शिका में आपके दस्तावेज़ साइट के पर्यावरणीय पदचिह्न को कम करने के लिए कुछ युक्तियां शामिल हैं।
अच्छी खबर यह है कि Starlight को चुनना एक बेहतरीन शुरुआत है।
Website Carbon Calculator के अनुसार, यह साइट [परीक्षण किए गए 99% वेब पेजों की तुलना में अधिक स्वच्छ है](https://www.websitecarbon.com/website/starlight-astro-build-getting-started/), जो प्रति पेज भेंट में 0.01 ग्राम CO₂ का उत्पादन करती है।
## पेज का वजन <a id="पेज-का-वजन"></a>

एक वेब पेज जितना अधिक डेटा स्थानांतरित करता है, उसे उतने ही अधिक शक्ति संसाधनों की आवश्यकता होती है।
एप्रिल 2023 में, [HTTP आर्काइव के डेटा](https://httparchive.org/reports/state-of-the-web) के अनुसार, औसत वेब पेज के लिए उपयोगकर्ता को 2,000 KB से अधिक डाउनलोड करने की आवश्यकता थी
Starlight ऐसे पेज बनाता है जो यथासंभव हल्के होते हैं।
उदाहरण के लिए, पहले दर्शन पर, एक उपयोगकर्ता 50 KB से कम संपीड़ित डेटा डाउनलोड करेगा - HTTP संग्रह माध्य का केवल 2.5%।
एक अच्छी कैशिंग रणनीति के साथ, बाद के नेविगेशन कम से कम 10 KB तक डाउनलोड हो सकते हैं।
### छवियाँ <a id="छवियाँ"></a>

जबकि Starlight एक अच्छी आधार रेखा प्रदान करता है, आपके द्वारा अपने दस्तावेज़ पेजों में जोड़ी गई छवियां आपके पेज का वजन तेजी से बढ़ा सकती हैं।
Starlight आपके Markdown और MDX फ़ाइलों में स्थानीय छवियों को अनुकूलित करने के लिए Astro के [अनुकूलित संपत्ति समर्थन](https://docs.astro.build/hi/guides/assets/) का उपयोग करता है।
### UI अवयव <a id="ui-अवयव"></a>

React या Vue जैसे UI फ्रेमवर्क के साथ निर्मित अवयव आसानी से एक पेज पर बड़ी मात्रा में Javascript जोड़ सकते हैं।
क्योंकि Starlight Astro पर बनाया गया है, [Astro द्वीप समूह](https://docs.astro.build/hi/concepts/islands/) की बदौलत इन जैसे अवयव डिफ़ॉल्ट रूप से **शून्य client-side Jacascript** लोड करते हैं।
### कैशिंग <a id="कैशिंग"></a>

कैशिंग का उपयोग यह नियंत्रित करने के लिए किया जाता है कि कोई ब्राउज़र पहले से डाउनलोड किए गए डेटा को कितनी देर तक संग्रहीत कर सकता है और उसका पुन: उपयोग करता है।
एक अच्छी कैशिंग रणनीति यह सुनिश्चित करती है कि उपयोगकर्ता को नई सामग्री बदलने पर जल्द से जल्द मिल जाए, लेकिन जब सामग्री नहीं बदली है तो उसे बार-बार डाउनलोड करने से भी बचा जा सकता है।
कैशिंग को कॉन्फ़िगर करने का सबसे आम तरीका [`Cache-Control` HTTP header](https://csswizardry.com/2019/03/cache-control-for-civilians/) है।
Starlight का उपयोग करते समय, आप `/_astro/` निर्देशिका में हर चीज़ के लिए एक लंबा cache समय निर्धारित कर सकते हैं।
इस निर्देशिका में CSS, JavaScript और अन्य बंडल संपत्तियां शामिल हैं जिन्हें अनावश्यक डाउनलोड को कम करते हुए हमेशा के लिए सुरक्षित रूप से cache किया जा सकता है:
```plaintext
Cache-Control: public, max-age=604800, immutable
```

कैशिंग को कैसे कॉन्फ़िगर करें यह आपके वेब होस्ट पर निर्भर करता है। उदाहरण के लिए, Vercel बिना किसी कॉन्फ़िगरेशन की आवश्यकता के आपके लिए इस कैशिंग रणनीति को लागू करता है, जबकि आप अपने परियोजना में `public/_headers` फ़ाइल जोड़कर [नेटलिफाई के लिए कस्टम हेडर](https://docs.netlify.com/routing/headers/) सेट कर सकते हैं:
```plaintext
/_astro/*  Cache-Control: public  Cache-Control: max-age=604800  Cache-Control: immutable
```

## शक्ति की खपत <a id="शक्ति-की-खपत"></a>

एक वेब पेज कैसे बनाया जाता है यह उपयोगकर्ता के उपकरण पर चलने में लगने वाली शक्ति को प्रभावित कर सकता है।
न्यूनतम Javascript का उपयोग करके, Starlight उपयोगकर्ता के फोन, टैबलेट या कंप्यूटर को पेजो को लोड करने और प्रस्तुत करने के लिए आवश्यक प्रसंस्करण शक्ति की मात्रा को कम कर देता है।
वैश्लेषिकी ट्रैकिंग स्क्रिप्ट या वीडियो एम्बेड जैसी JavaScript-भारी सामग्री सुविधाएं जोड़ते समय सावधान रहें क्योंकि ये पेज शक्ति उपयोग को बढ़ा सकते हैं।
यदि आपको विश्लेषण की आवश्यकता है, तो [Cabin](https://withcabin.com/), [Fathom](https://usefathom.com/) या [Plausible](https://plausible.io/) जैसे हल्के विकल्प चुनने पर विचार करें।
[उपयोगकर्ता इंटरैक्शन पर वीडियो लोड](https://web.dev/iframe-lazy-loading/) होने की प्रतीक्षा करके YouTube और Vimeo वीडियो जैसे एंबेड को बेहतर बनाया जा सकता है।
[`astro-embed`](https://www.npmjs.com/package/astro-embed) जैसे पैकेज सामान्य सेवाओं के लिए मदद कर सकते हैं।
## होस्टिंग <a id="होस्टिंग"></a>

जहां एक वेब पेज होस्ट किया गया है, उसका इस बात पर बड़ा प्रभाव पड़ सकता है कि आपकी दस्तावेज़ीकरण साइट पर्यावरण के अनुकूल कितनी है।
डेटा सेंटर और सर्वर फ़ार्म का बड़ा पारिस्थितिक प्रभाव हो सकता है, जिसमें उच्च बिजली की खपत और पानी का गहन उपयोग शामिल है।
नवीकरणीय शक्ति का उपयोग करने वाले होस्ट को चुनने का मतलब आपकी साइट के लिए कम कार्बन उत्सर्जन होगा। [Green Web Directory](https://www.thegreenwebfoundation.org/directory/) एक उपकरण है जो आपको होस्टिंग कंपनियों को ढूंढने में मदद कर सकता है।
## तुलना <a id="तुलना"></a>

क्या आप जानना चाहते हैं कि अन्य दस्तावेज़ीकरण फ्रेमवर्क की तुलना कैसे की जाती है?
[Website Carbon Calculator](https://www.websitecarbon.com/) के साथ ये परीक्षण विभिन्न उपकरणों के साथ बनाए गए समान पृष्ठों की तुलना करते हैं।
```mermaid
block-beta
columns 3
  h_0["<b>फ्रेमवर्क</b>"]
  h_1["<b>प्रति पृष्ठ विज़िट CO₂</b>"]
  h_2["<b>रेटिंग</b>"]
  c_0_0["Starlight"]
  c_0_1["0.01g"]
  c_0_2["A+"]
  c_1_0["Read the Docs"]
  c_1_1["0.05g"]
  c_1_2["A+"]
  c_2_0["Sphinx"]
  c_2_1["0.06g"]
  c_2_2["A+"]
  c_3_0["VitePress"]
  c_3_1["0.07g"]
  c_3_2["A+"]
  c_4_0["Docus"]
  c_4_1["0.09g"]
  c_4_2["A+"]
  c_5_0["docsify"]
  c_5_1["0.10g"]
  c_5_2["A"]
  c_6_0["Nextra"]
  c_6_1["0.11g"]
  c_6_2["A"]
  c_7_0["MkDocs"]
  c_7_1["0.19g"]
  c_7_2["B"]
  c_8_0["Docusaurus"]
  c_8_1["0.21g"]
  c_8_2["B"]
  c_9_0["GitBook"]
  c_9_1["0.43g"]
  c_9_2["C"]
  c_10_0["Mintlify"]
  c_10_1["1.22g"]
  c_10_2["F"]
```

| फ्रेमवर्क | प्रति पृष्ठ विज़िट CO₂ | रेटिंग |
|---|---|---|
| [Starlight](https://www.websitecarbon.com/website/starlight-astro-build-getting-started/) | 0.01g | A+ |
| [Read the Docs](https://www.websitecarbon.com/website/docs-readthedocs-io-en-stable-index-html/) | 0.05g | A+ |
| [Sphinx](https://www.websitecarbon.com/website/sphinx-doc-org-en-master-usage-quickstart-html/) | 0.06g | A+ |
| [VitePress](https://www.websitecarbon.com/website/vitepress-dev-guide-what-is-vitepress/) | 0.07g | A+ |
| [Docus](https://www.websitecarbon.com/website/docus-dev-introduction-getting-started/) | 0.09g | A+ |
| [docsify](https://www.websitecarbon.com/website/docsify-js-org/) | 0.10g | A |
| [Nextra](https://www.websitecarbon.com/website/nextra-site-docs-docs-theme-start/) | 0.11g | A |
| [MkDocs](https://www.websitecarbon.com/website/mkdocs-org-getting-started/) | 0.19g | B |
| [Docusaurus](https://www.websitecarbon.com/website/docusaurus-io-docs/) | 0.21g | B |
| [GitBook](https://www.websitecarbon.com/website/docs-gitbook-com/) | 0.43g | C |
| [Mintlify](https://www.websitecarbon.com/website/mintlify-com-docs-quickstart/) | 1.22g | F |


डेटा 22 जुलाई 2024 को एकत्र किया गया। नवीनतम आंकड़े देखने के लिए लिंक पर क्लिक करें।
## और अधिक संसाधन <a id="और-अधिक-संसाधन"></a>

### उपकरण <a id="उपकरण"></a>

- [Website Carbon Calculator](https://www.websitecarbon.com/)
- [GreenFrame](https://greenframe.io/)
- [Ecograder](https://ecograder.com/)
- [WebPageTest Carbon Control](https://www.webpagetest.org/carbon-control/)

### लेख और वार्ता <a id="लेख-और-वार्ता"></a>

- [“Building a greener web”](https://youtu.be/EfPoOt7T5lg), Michelle Barker द्वारा वार्ता
- [“Sustainable Web Development Strategies Within An Organization”](https://www.smashingmagazine.com/2022/10/sustainable-web-development-strategies-organization/), Michelle Barker का लेख
- [“A sustainable web for everyone”](https://2021.stateofthebrowser.com/speakers/tom-greenwood/), Tom Greenwood द्वारा वार्ता
- [“How Web Content Can Affect Power Usage”](https://webkit.org/blog/8970/how-web-content-can-affect-power-usage/), Benjamin Poulain और Simon Fraser का लेख