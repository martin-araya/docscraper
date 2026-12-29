---
title: Documentazione ecologica | Starlight
source_url: https://starlight.astro.build/it/environmental-impact
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:10.624994Z'
content_hash: b6f5ecca2f27084f562c4ad6d6dbc318049839c373bdadd73b41a4947bd0677b
breadcrumbs: []
parent: null
order: 290
license: null
---

# Documentazione ecologica <a id="_top"></a>

Le stime dell’impatto ambientale del web si aggirano tra il [2%](https://www.sciencefocus.com/science/what-is-the-carbon-footprint-of-the-internet/) e il [4% delle emissioni globali di gas serra](https://www.bbc.com/future/article/20200305-why-your-internet-habits-are-not-as-clean-as-you-think), equivalente circa alle emissioni dell’industria aerea.
Ci sono molti complessi fattori per calcolare l’impatto ambientale di un sito web, ma questa guida include dei consigli per ridurre l’impronta ecologica del tuo sito.
La buona notizia è che scegliere Starlight è un ottimo punto di partenza.
Secondo il Website Carbon Calculator, questo sito è [più pulito del 99% delle pagine web testate](https://www.websitecarbon.com/website/starlight-astro-build-getting-started/), producendo 0,01 g di CO₂ per pagina visitata.
## Peso per pagina <a id="peso-per-pagina"></a>

Più dati una pagina web trasferisce, più risorse energetiche sono necessarie.
Nell’aprile 2023, la pagina web media richiede all’utente di scaricare più di 2.000 KB secondo i [dati dell’HTTP Archive](https://httparchive.org/reports/state-of-the-web).
Starlight costruisce le pagine nel modo più leggero possibile.
Per esempio, alla prima visita, l’utente scaricherà meno di 50 KB di dati compressi — soltanto il 2,5 % della media dell’HTTP Archive.
Inoltre, con una strategia appropriata di cache, successive visite potranno richiedere solamente 10 KB.
### Immagini <a id="immagini"></a>

Anche se Starlight fornisce un buon punto di partenza, le immagini possono velocemente aumentare il peso della pagina.
Starlight usa il [supporto ottimizzato degli asset](https://docs.astro.build/en/guides/assets/) di Astro per ottimizzare le immagini nei file Markdown e MDX.
### Componenti UI <a id="componenti-ui"></a>

I componenti costruiti con framework UI come React o Vue possono facilmente aggiungere grandi quantità di JavaScript nella pagina.
Dato che Starlight è costruito su Astro, i componenti come questo caricano **zero JavaScript all’utente per default** grazie alle [Isole Astro](https://docs.astro.build/en/concepts/islands/).
### Caching <a id="caching"></a>

La cache è utilizzata per salvare per un periodo di tempo dati già scaricati in modo che il browser possa riutilizzarli.
Una buona strategia di cache permette all’utente di scaricare nuovi contenuti il prima possibile quando cambiano, ma anche evitare di scaricare nuovamente gli stessi più volte quando non sono cambiati.
Il modo più comune per configurarla è grazie al [`Cache-Control` header HTTP](https://csswizardry.com/2019/03/cache-control-for-civilians/).
Quando si utilizza Starlight, puoi controllare per quanto tempo salvare in cache nella cartella `/_astro/`.
Questa cartella contiene CSS, JavaScript e altri asset che possono essere salvati in cache per sempre, riducendo download non necessari:
```plaintext
Cache-Control: public, max-age=604800, immutable
```

La configurazione della cache dipende dal tuo host. Per esempio, Vercel applica questa strategia di cache per te senza configurazione richiesta, mentre puoi specificare degli [headers personalizzati per Netlify](https://docs.netlify.com/routing/headers/) aggiungendo il file `public/_headers` nel progetto:
```plaintext
/_astro/*  Cache-Control: public  Cache-Control: max-age=604800  Cache-Control: immutable
```

## Consumo energetico <a id="consumo-energetico"></a>

Come una pagina web sia costruita può impattare l’energia richiesta per visualizzarla nel dispositivo dell’utente.
Starlight riduce il consumo energetico del cellulare, tablet o computer che l’utente utilizza sfruttando pochissimo JavaScript.
Bisogna fare attenzione quando si vuole aggiungere funzionalità come script analitici o contenuti che utilizzano grandi quantità di JavaScript come video incorporati, dato che questi possono aumentare il consumo energetico.
Se necessario, si considerino [Cabin](https://withcabin.com/), [Fathom](https://usefathom.com/), o [Plausible](https://plausible.io/) per funzionalità analitiche siccome non sono pesanti.
Video integrati come YouTube e Vimeo possono essere migliorati aspettando di [caricare il video dopo interazione](https://web.dev/iframe-lazy-loading/).
Pacchetti come [`astro-embed`](https://www.npmjs.com/package/astro-embed) possono aiutare per servizi comuni.
## Hosting <a id="hosting"></a>

La piattaforma utilizzata per hostare un sito può avere un impatto significativo per l’impronta ecologica.
I data center e server farm possono impattare di molto l’ambiente, usando grandi quantità di energia elettrica e d’acqua.
Scegliere un host che usi energia da fonti rinnovabili significa ridurre le emissioni di gas serra per il tuo sito. Il [Green Web Directory](https://www.thegreenwebfoundation.org/directory/) è uno degli strumenti che si possono utilizzare per trovare host di questo tipo.
## Comparazioni <a id="comparazioni"></a>

Curioso di come altri framework per documentazioni si comparano?
Questi test eseguiti con [Website Carbon Calculator](https://www.websitecarbon.com/) confrontano pagine simili costruite con diversi framework.
```mermaid
block-beta
columns 3
  h_0["<b>Framework</b>"]
  h_1["<b>CO₂ per visita</b>"]
  h_2["<b>Voto</b>"]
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

| Framework | CO₂ per visita | Voto |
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


Dati collezionati il 22 Luglio 2024. Clicca i link per vedere i dati aggiornati.
## Altre risorse <a id="altre-risorse"></a>

### Strumenti <a id="strumenti"></a>

- [Website Carbon Calculator](https://www.websitecarbon.com/)
- [GreenFrame](https://greenframe.io/)
- [Ecograder](https://ecograder.com/)
- [WebPageTest Carbon Control](https://www.webpagetest.org/carbon-control/)

### Articoli e discussioni <a id="articoli-e-discussioni"></a>

- [“Building a greener web”](https://youtu.be/EfPoOt7T5lg), conferenza di Michelle Barker
- [“Sustainable Web Development Strategies Within An Organization”](https://www.smashingmagazine.com/2022/10/sustainable-web-development-strategies-organization/), articolo di Michelle Barker
- [“A sustainable web for everyone”](https://2021.stateofthebrowser.com/speakers/tom-greenwood/), conferenza di Tom Greenwood
- [“How Web Content Can Affect Power Usage”](https://webkit.org/blog/8970/how-web-content-can-affect-power-usage/), articolo di Benjamin Poulain e Simon Fraser