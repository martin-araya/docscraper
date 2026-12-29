---
title: Documentação ecológica | Starlight
source_url: https://starlight.astro.build/pt-pt/environmental-impact
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:40.980153Z'
content_hash: 5b407c7d4c18378960617001447e899be386135938295ce48a332dbea3b7fcee
breadcrumbs: []
parent: null
order: 435
license: null
---

# Documentação ecológica <a id="_top"></a>

As estimativas para o impacto climático da indústria web variam entre [2%](https://www.sciencefocus.com/science/what-is-the-carbon-footprint-of-the-internet/) e [4% das emissões globais de carbono](https://www.bbc.com/future/article/20200305-why-your-internet-habits-are-not-as-clean-as-you-think), aproximadamente o equivalente às emissões da indústria aeronáutica.
Há vários fatores complexos no cálculo do impacto ecológico de um website, mas este guia inclui algumas dicas para reduzir a pegada ambiental do seu site de documentação.
A boa noticía é que, escolher o Starlight já é um bom começo!
De acordo com o “Website Carbon Calculator”, este site é [mais limpo do que 99% das páginas web testadas](https://www.websitecarbon.com/website/starlight-astro-build-getting-started/), produzindo 0.01g de CO₂ por cada visita à página.
## Peso da página <a id="peso-da-página"></a>

Quanto mais dados uma página web transfere mais recursos energéticos são necessários.
De acordo com [dados do HTTP Archive](https://httparchive.org/reports/state-of-the-web), em Abril de 2023, uma página web mediana necessitava que o utilizador baixasse mais de 2,000 KB.
O Starlight constrói páginas que são o mais leve possível.
Por exemplo, na primeira visita, um utilizador vai descarregar menos do que 50 KB de dados comprimidos, ou seja, apenas 2.5% da mediana indicada pelo HTTP Archive.
Com uma boa estratégia de *cache*, as navegações subsequentes podem descarregar tão pouco quanto 10 KB.
### Imagens <a id="imagens"></a>

Enquanto o Starlight providencia uma boa base, as imagens que você adicionar à sua documentação podem aumentar o peso da sua página rapidamente.
O Starlight usa o [suporte a assets otimizados](https://docs.astro.build/en/guides/images/) do Astro para otimizar imagens locais nos seus arquivos Markdown e MDX.
### Componentes de UI <a id="componentes-de-ui"></a>

Os componentes construídos com frameworks de UI como React ou Vue podem facilmente adicionar grandes quantidades de JavaScript a uma página.
Porque o Starlight é construído com o Astro, e graças às [Ilhas Astro](https://docs.astro.build/pt-br/concepts/islands/), esses componentes carregam, **por padrão, zero código JavaScript no lado do cliente**.
### *Cache* <a id="cache"></a>

A *Cache* é usada para controlar por quanto tempo um navegador armazena e reutiliza os dados já descarregados.
Uma boa estratégia de *caching* garante que um utilizador receba o conteúdo novo o mais cedo possível assim que ele muda, mas também evita descarregar inutil e repetidamente o mesmo conteúdo sem que ele mude.
A forma mais comum de configurar a *cache* é com o [header HTTP `Cache-Control`](https://csswizardry.com/2019/03/cache-control-for-civilians/).
Ao utilizar o Starlight, você pode definir um grande tempo de cache para todo o conteúdo do diretório `/_astro/`.
Este diretório contém CSS, JavaScript e outros artefactos em *bundle* que podem ser seguramente *cached* para sempre, reduzindo assim downloads desnecessários:
```plaintext
Cache-Control: public, max-age=604800, immutable
```

A forma de configurar a *cache* depende do seu alojamento web. Por exemplo, o Vercel aplica por você esta estratégia de *cache* sem necessidade de configuração adicional, já a definição de [cabeçalhos customizados para Netlify](https://docs.netlify.com/routing/headers/) necessita que adicione um arquivo `public/_headers` ao seu projeto:
```plaintext
/_astro/*  Cache-Control: public  Cache-Control: max-age=604800  Cache-Control: immutable
```

## Consumo de energia <a id="consumo-de-energia"></a>

A forma com que uma página web é construída pode ter impacto na energia necessária para executá-la no dispositivo de um utilizador.
Por utilizar JavaScript ao mínimo, o Starlight reduz a quantidade de energia de processamento que o celular, tablet ou computador de um utilizador precisa para carregar e renderizar páginas.
Tenha atenção ao adicionar funcionalidades como scripts de rastreamento de *Analytics* ou conteúdo cheio de JavaScript como embeds de vídeo já que estes podem aumentar o consumo de energia da página.
Se você precisa de *Analytics*, considere escolher uma opção leve como [Cabin](https://withcabin.com/), [Fathom](https://usefathom.com/) ou [Plausible](https://plausible.io/).
Embeds como vídeos do YouTube e Vimeo podem ser melhorados se [carregar o vídeo mediante a interação do usuário](https://web.dev/iframe-lazy-loading/).
Pacotes como o [`astro-embed`](https://www.npmjs.com/package/astro-embed) podem ajudá-lo com alguns dos serviços comuns.
## Alojamento <a id="alojamento"></a>

O lugar onde uma página web é alojada pode ter um grande impacto no quão amigável ao ambiente o seu site de documentação é.
Os centros de dados e de servidores podem ter um grande impacto ecológico, incluindo alto consumo de eletricidade e uso intensivo de água.
Escolher um alojamento que utiliza energia renovável significará menos emissões de carbono para o seu site. A [Green Web Directory](https://www.thegreenwebfoundation.org/directory/) é uma ferramenta que poderá ajudá-lo a encontrar empresas de alojamento.
## Comparações <a id="comparações"></a>

Está curioso para comparar com os outros frameworks de documentação?
Estes testes realizados com o [Website Carbon Calculator](https://www.websitecarbon.com/) comparam páginas semelhantes construídas com diferentes ferramentas.
```mermaid
block-beta
columns 3
  h_0["<b>Framework</b>"]
  h_1["<b>CO₂ per page visit</b>"]
  h_2["<b>Rating</b>"]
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

| Framework | CO₂ per page visit | Rating |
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


Dados recolhidos a 22 de Julho de 2024. Clique num dos links para ver os valores atualizados.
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