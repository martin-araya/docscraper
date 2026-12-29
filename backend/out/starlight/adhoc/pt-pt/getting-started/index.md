---
title: Introdução | Starlight
source_url: https://starlight.astro.build/pt-pt/getting-started
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:35.528792Z'
content_hash: 4fd946d2d9d852ef63adfad839207bdbef2f110bd6324df675f63a17b099e2aa
breadcrumbs: []
parent: null
order: 436
license: null
---

# Introdução <a id="_top"></a>

O Starlight é um tema de documentação cheio de funcionalidades construído em cima do framework [Astro](https://astro.build).
Este guia irá ajudá-lo a começar um novo projeto.
Consulte as [instruções de instalação manual](/pt-pt/manual-setup/) para adicionar o Starlight a um projeto Astro já existente.
## Início Rápido <a id="início-rápido"></a>

### Crie um novo projeto <a id="crie-um-novo-projeto"></a>

Crie um novo projeto Astro + Starlight executando o seguinte comando no seu terminal:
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

Isto irá criar um novo [diretório de projeto](/pt-pt/guides/project-structure/) com todos os arquivos e configurações necessárias para o seu novo site.
### Inicie o servidor de desenvolvimento <a id="inicie-o-servidor-de-desenvolvimento"></a>

Quando estiver a trabalhar localmente, o [servidor de desenvolvimento do Astro](https://docs.astro.build/pt-br/reference/cli-reference/#astro-dev) permitirá visualizar seu trabalho e atualizar automaticamente o seu navegador após fazer alterações.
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

Será exibida uma mensagem no seu terminal com o URL para a visualização local.
Abra esse URL para começar a navegar no seu site.
### Crie conteúdo <a id="crie-conteúdo"></a>

O Starlight está pronto para você adicionar novos conteúdos, ou trazer os seus arquivos existentes!
Adicione páginas ao seu site criando ficheiros *Markdown* no directório `src/content/docs/`.
Saiba mais acerca de *routing* baseado em ficheiros e suporte para ficheiros MDX e Markdoc no guia [“Páginas”](/pt-pt/guides/pages/).
### Próximos passos <a id="próximos-passos"></a>

- **Configurar:** Descubra opções comuns em [“Customização do Starlight”](/pt-pt/guides/customization/).
- **Navegar:** Configure a barra lateral com o guia [“Barra lateral de navegação”](/pt-pt/guides/sidebar/).
- **Componentes:** Conheça os cartões, separadores e outros componentes integrados no guia [“Componentes”](/pt-pt/components/using-components/).
- **Deploy:** Publique o seu projeto com a ajuda do guia [“Deploy do seu site Astro”](https://docs.astro.build/pt-br/guides/deploy/) na documentação do Astro.

## Atualizar o Starlight <a id="atualizar-o-starlight"></a>

O Starlight é uma integração do Astro. Pode atualizá-lo, como outros pacotes Astro, executando no seu terminal o seguinte comando:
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
## Solucionar Problemas no Starlight <a id="solucionar-problemas-no-starlight"></a>

Utilize as páginas de referência [configuração do projeto](/pt-pt/reference/configuration/) e [configuração do frontmatter para cada página](/pt-pt/reference/frontmatter/) para garantir que seu site Starlight está configurado e a funcionar corretamente.
Confira os guias na barra lateral para ajudá-lo a adicionar conteúdo e a personalizar o seu site Starlight.
Se não encontrar a sua resposta nesta documentação, visite por favor a [documentação do Astro](https://docs.astro.build/pt-br/) para consultar uma documentação mais completa sobre o Astro.
A sua dúvida pode ser respondida se entender como é que o Astro funciona no geral e por debaixo do tema Starlight.
Pode ainda procurar por [problemas conhecidos do Starlight no GitHub](https://github.com/withastro/starlight/issues), e obter ajuda no [Discord do Astro](https://astro.build/chat/) com a nossa ativa e amigável comunidade! Envie perguntas no nosso fórum `#support` com a tag “starlight”, ou visite o canal dedicado `#starlight` para discutir o desenvolvimento atual e mais!