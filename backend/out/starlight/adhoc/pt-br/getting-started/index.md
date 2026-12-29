---
title: Introdução | Starlight
source_url: https://starlight.astro.build/pt-br/getting-started
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:26.616555Z'
content_hash: 7975b4568233faf8d85896a3bf343e75de498f78216f49c1152576670e16ee5d
breadcrumbs: []
parent: null
order: 400
license: null
---

# Introdução <a id="_top"></a>

Starlight é um tema de documentação cheio de funcionalidades construído em cima do framework [Astro](https://astro.build).
Esse guia o ajudará a iniciar um novo projeto.
Consulte as [instruções de instalação manual](/pt-br/manual-setup/) para adicionar Starlight a um projeto Astro existente.
## Início Rápido <a id="início-rápido"></a>

### Crie um novo projeto <a id="crie-um-novo-projeto"></a>

Crie um novo projeto Astro + Starlight executando o seguinte comando em seu terminal:
<!-- tab: npm -->

```sh
npm create astro@latest -- --template starlight
```
<!-- tab: pnpm -->

```sh
pnpm create astro --template starlight
```
<!-- tab: Yarn -->

```sh
yarn create astro --template starlight
```

Isso irá criar um novo [diretório de projeto](/pt-br/guides/project-structure/) com todos os arquivos e configurações necessárias para o seu site.
### Inicie o servidor de desenvolvimento <a id="inicie-o-servidor-de-desenvolvimento"></a>

Quando estiver trabalhando localmente, o [servidor de desenvolvimento do Astro](https://docs.astro.build/pt-br/reference/cli-reference/#astro-dev) permite visualizar seu trabalho e atualizar automaticamente seu navegador ao fazer alterações.
Dentro do diretório do seu projeto, execute o seguinte comando para iniciar o servidor de desenvolvimento:
<!-- tab: npm -->

```sh
npm run dev
```
<!-- tab: pnpm -->

```sh
pnpm dev
```
<!-- tab: Yarn -->

```sh
yarn dev
```

Será exibida uma mensagem em seu terminal com a URL para visualização local.
Abra esta URL para começar a navegar no seu site.
### Crie conteúdo <a id="crie-conteúdo"></a>

Starlight está pronto para você adicionar novo conteúdo, ou trazer seus arquivos existentes!
Adicione novas páginas ao seu site criando arquivos Markdown na pasta `src/content/docs/`.
Leia mais sobre roteamento baseado em arquivos e suporte para arquivos MDX e Markdoc no guia de [“Páginas”](/pt-br/guides/pages/).
### Próximos passos <a id="próximos-passos"></a>

- **Configurar:** Descubra opções comuns em [“Customizando Starlight”](/pt-br/guides/customization/).
- **Navegar:** Configure a barra lateral com o guia [“Barra lateral de navegação”](/pt-br/guides/sidebar/).
- **Componentes:** Conheça os cartões, abas e outros componentes integrados no guia [“Componentes”](/pt-br/components/using-components/).
- **Deploy:** Publique seu projeto com o guia [“Deploy do seu site Astro”](https://docs.astro.build/pt-br/guides/deploy/) na documentação do Astro.

## Atualizando Starlight <a id="atualizando-starlight"></a>

Starlight é uma integração Astro. Você pode atualiza-lo e outros pacotes Astro com o seguinte comando em seu terminal:
<!-- tab: npm -->

```sh
npx @astrojs/upgrade
```
<!-- tab: pnpm -->

```sh
pnpm dlx @astrojs/upgrade
```
<!-- tab: Yarn -->

```sh
yarn dlx @astrojs/upgrade
```

Consulte o [histórico de mudanças do Starlight](https://github.com/withastro/starlight/blob/main/packages/starlight/CHANGELOG.md) para ver a lista completa das alterações feitas em cada versão.
## Solucionando Problemas no Starlight <a id="solucionando-problemas-no-starlight"></a>

Use as páginas de referência [configuração do projeto](/pt-br/reference/configuration/) e [configuração do frontmatter para cada página](/pt-br/reference/frontmatter/) para garantir que seu site Starlight esteja configurado e funcionando corretamente.
Confira os guias na barra lateral para ajudá-lo a adicionar conteúdo e personalizar seu site Starlight.
Se a sua resposta não pôde ser encontrada nessa documentação, por favor visite a [documentação do Astro](https://docs.astro.build/pt-br/) para uma documentação mais completa sobre o Astro.
Sua pergunta pode ser respondida ao entender como o Astro funciona no geral, por debaixo do tema Starlight.
Você também pode checar por quaisquer [problemas conhecidos do Starlight no GitHub](https://github.com/withastro/starlight/issues), e conseguir ajuda no [Discord do Astro](https://astro.build/chat/) da nossa ativa e amigável comunidade! Envie perguntas em nosso fórum `#support` com a tag “starlight”, ou visite nosso canal dedicado `#starlight` para discutir o desenvolvimento atual e mais!