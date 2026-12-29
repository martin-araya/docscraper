---
title: Documentação amigável ao meio ambiente | Starlight
source_url: https://starlight.astro.build/pt-br/environmental-impact
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:32.527269Z'
content_hash: 58fa18cf06acba04b43636907241a6ec4fecccb58e92c2453a4c5049cb44af3b
breadcrumbs: []
parent: null
order: 399
license: null
---

# Documentação amigável ao meio ambiente <a id="_top"></a>

Estimativas para o impacto climático da indústria web variam entre [2%](https://www.sciencefocus.com/science/what-is-the-carbon-footprint-of-the-internet/) e [4% da emissão global de carbono](https://www.bbc.com/future/article/20200305-why-your-internet-habits-are-not-as-clean-as-you-think), aproximadamente equivalente as emissões da indústria aeronáutica.
Há vários fatores complexos no cálculo do impacto ecológico de um website, mas este guia inclui algumas dicas para reduzir a pegada ambiental do seu site de documentação.
A boa noticía é, escolher Starlight é um bom começo.
De acordo com o “Website Carbon Calculator”, este site é [mais limpo que 99% das páginas web testadas](https://www.websitecarbon.com/website/starlight-astro-build-getting-started/), produzindo 0.01g de CO₂ por visita da página.
## Peso da página <a id="peso-da-página"></a>

Quanto mais dados uma página web transfere, mais recursos energéticos são necessários.
Em Abril de 2023, uma página web mediana necessitava que o usuário baixasse mais que 2,000 KB de acordo com [dados do HTTP Archive](https://httparchive.org/reports/state-of-the-web).
Starlight constrói páginas que são o mais leve possível.
Por exemplo, em uma primeira visita, um usuário vai baixar menos do que 50 KB de dados comprimidos — apenas 2.5% da mediana do HTTP Archive.
Com uma boa estratégia de cacheamento, navegações subsequentes podem baixar tão pouco quanto 10 KB.
### Imagens <a id="imagens"></a>

Enquanto Starlight providencia uma boa base, imagens que você adiciona a sua documentação podem rapidamente aumentar o peso da sua página.
Starlight usa o [suporte a assets otimizados](https://docs.astro.build/pt-br/guides/assets/) do Astro para otimizar imagens locais em seus arquivos Markdown e MDX.
### Componentes de UI <a id="componentes-de-ui"></a>

Componentes construídos com frameworks de UI como React ou Vue podem facilmente adicionar grandes quantidades de JavaScript a uma página.
Pelo Starlight ser construído com Astro, componentes assim carregam **zero JavaScript no lado do cliente por padrão** graças a [Ilhas Astro](https://docs.astro.build/pt-br/concepts/islands/).
### Cacheamento <a id="cacheamento"></a>

Cacheamento é usado para controlar por quanto tempo um navegador armazena e reutiliza dados já baixados.
Uma boa estratégia de cacheamento garante que um usuário receba conteúdo novo o mais cedo possível quando ele muda, mas também evita baixar inutilmente o mesmo conteúdo de novo e de novo enquanto ele não mudou.
A forma mais comum de configurar cacheamento é com o [header HTTP `Cache-Control`](https://csswizardry.com/2019/03/cache-control-for-civilians/).
Enquanto utiliza Starlight, você pode definir um grande tempo de cache para tudo no diretório `/_astro/`.
Esse diretório contém CSS, JavaScript e outros assets em bundle que podem ser seguramente cacheados para sempre, reduzindo downloads desnecessários:
```plaintext
Cache-Control: public, max-age=604800, immutable
```

Como configurar cacheamento depende da sua hospedagem web. Por exemplo, a Vercel aplica essa estratégia de cacheamento para você sem nenhuma configuração necessária, enquanto você pode definir [cabeçalhos customizados para Netlify](https://docs.netlify.com/routing/headers/) ao adicionar um arquivo `public/_headers` ao seu projeto:
```plaintext
/_astro/*  Cache-Control: public  Cache-Control: max-age=604800  Cache-Control: immutable
```

## Consumo de energia <a id="consumo-de-energia"></a>

A forma com que uma página web é construída pode impactar a energia necessária para executá-la no dispositivo de um usuário.
Por utilizar JavaScript ao mínimo, Starlight reduz a quantidade de poder de processamento que o celular, tablet ou computador de um usuário precisa para carregar e renderizar páginas.
Seja cuidadoso ao adicionar funcionalidades como scripts de rastreamento de analytics ou conteúdo cheio de JavaScript como embeds de vídeo já que estes podem aumentar o consumo de energia da página.
Se você precisa de analytics, considere escolher uma opção leve como [Cabin](https://withcabin.com/), [Fathom](https://usefathom.com/) ou [Plausible](https://plausible.io/).
Embeds como vídeos do YouTube e Vimeo podem ser melhorados por esperar para [carregar o vídeo conforme interação do usuário](https://web.dev/iframe-lazy-loading/).
Pacotes como [`astro-embed`](https://www.npmjs.com/package/astro-embed) podem ajudar com serviços comuns.
## Hospedagem <a id="hospedagem"></a>

O lugar onde uma página web é hospedada podem ter um grande impacto no quão amigável ao ambiente seu site de documentação é.
Centro de dados e fazendas de servidores podem ter um grande impacto ecológico, incluindo alto consumo de eletricidade e uso intensivo de água.
Escolher uma hospedagem que utiliza energia renovável significará menos emissões de carbono para o seu site. A [Green Web Directory](https://www.thegreenwebfoundation.org/directory/) é uma ferramenta que pode ajudá-lo a encontrar empresas de hospedagem.
## Comparações <a id="comparações"></a>

Curioso para saber como outros frameworks de documentação se comparam?
Esses testes com o [Website Carbon Calculator](https://www.websitecarbon.com/) comparam páginas similares construídas com diferentes ferramentas.
```mermaid
block-beta
columns 2
  h_0["<b>Framework</b>"]
  h_1["<b>CO₂ por visita da página</b>"]
  c_0_0["Starlight"]
  c_0_1["0.01g"]
  c_1_0["VitePress"]
  c_1_1["0.05g"]
  c_2_0["Docus"]
  c_2_1["0.05g"]
  c_3_0["Sphinx"]
  c_3_1["0.07g"]
  c_4_0["MkDocs"]
  c_4_1["0.10g"]
  c_5_0["Nextra"]
  c_5_1["0.11g"]
  c_6_0["docsify"]
  c_6_1["0.11g"]
  c_7_0["Docusaurus"]
  c_7_1["0.24g"]
  c_8_0["Read the Docs"]
  c_8_1["0.24g"]
  c_9_0["GitBook"]
  c_9_1["0.71g"]
```

| Framework | CO₂ por visita da página |
|---|---|
| [Starlight](https://www.websitecarbon.com/website/starlight-astro-build-getting-started/) | 0.01g |
| [VitePress](https://www.websitecarbon.com/website/vitepress-dev-guide-what-is-vitepress/) | 0.05g |
| [Docus](https://www.websitecarbon.com/website/docus-dev-introduction-getting-started/) | 0.05g |
| [Sphinx](https://www.websitecarbon.com/website/sphinx-doc-org-en-master-usage-quickstart-html/) | 0.07g |
| [MkDocs](https://www.websitecarbon.com/website/mkdocs-org-getting-started/) | 0.10g |
| [Nextra](https://www.websitecarbon.com/website/nextra-site-docs-docs-theme-start/) | 0.11g |
| [docsify](https://www.websitecarbon.com/website/docsify-js-org/) | 0.11g |
| [Docusaurus](https://www.websitecarbon.com/website/docusaurus-io-docs/) | 0.24g |
| [Read the Docs](https://www.websitecarbon.com/website/docs-readthedocs-io-en-stable-index-html/) | 0.24g |
| [GitBook](https://www.websitecarbon.com/website/docs-gitbook-com/) | 0.71g |


Dados coletados em 14 de Maio de 2023. Clique num dos links para ver valores atualizados.
## Mais recursos <a id="mais-recursos"></a>

### Ferramentas <a id="ferramentas"></a>

- [Website Carbon Calculator](https://www.websitecarbon.com/)
- [GreenFrame](https://greenframe.io/)
- [Ecograder](https://ecograder.com/)
- [WebPageTest Carbon Control](https://www.webpagetest.org/carbon-control/)

### Artigos e palestras <a id="artigos-e-palestras"></a>

- [“Building a greener web”](https://youtu.be/EfPoOt7T5lg), palestra por Michelle Barker
- [“Sustainable Web Development Strategies Within An Organization”](https://www.smashingmagazine.com/2022/10/sustainable-web-development-strategies-organization/), artigo por Michelle Barker
- [“A sustainable web for everyone”](https://2021.stateofthebrowser.com/speakers/tom-greenwood/), palestra por Tom Greenwood
- [“How Web Content Can Affect Power Usage”](https://webkit.org/blog/8970/how-web-content-can-affect-power-usage/), artigo por Benjamin Poulain e Simon Fraser