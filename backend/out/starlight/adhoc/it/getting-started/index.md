---
title: Come iniziare | Starlight
source_url: https://starlight.astro.build/it/getting-started
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:20.478535Z'
content_hash: 42297e9b349f319b7e0c4a9a270687395cf0b3d40d0cd248a8090e4c56c4b5bd
breadcrumbs: []
parent: null
order: 291
license: null
---

# Come iniziare <a id="_top"></a>

Starlight è un tema di documentazione completo di funzionalità costruito sulla base del framework [Astro](https://astro.build/).
Questa guida ti aiuterà a iniziare con un nuovo progetto.
Consulta le [istruzioni di configurazione manuale](/it/manual-setup/) per aggiungere Starlight a un progetto Astro esistente.
## Avvio Rapido <a id="avvio-rapido"></a>

### Crea un nuovo progetto <a id="crea-un-nuovo-progetto"></a>

Crea un nuovo progetto Astro + Starlight eseguendo il seguente comando nel tuo terminale:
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

Questo creerà una nuova [directory di progetto](/it/guides/project-structure/) con tutti i file e le configurazioni necessari per il tuo sito.
### Avvia il server di sviluppo <a id="avvia-il-server-di-sviluppo"></a>

Quando lavori in locale, il [server di sviluppo di Astro](https://docs.astro.build/it/reference/cli-reference/#astro-dev) ti consente di visualizzare in anteprima il tuo lavoro e aggiorna automaticamente il browser quando apporti modifiche.
All’interno della directory del progetto, esegui il seguente comando per avviare il server di sviluppo:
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

Questo registrerà un messaggio nel tuo terminale con l’URL dell’anteprima locale.
Apri questo URL per iniziare a navigare nel tuo sito.
### Aggiungi contenuti <a id="aggiungi-contenuti"></a>

Starlight è pronto per aggiungere nuovi contenuti o portare i tuoi file esistenti!
Aggiungi nuove pagine al tuo sito creando file Markdown nella directory `src/content/docs/`.
Leggi di più sulla navigazione basata su file e sul supporto per i file MDX e Markdoc nella guida [“Pagine”](/it/guides/pages/).
### Prossimi passi <a id="prossimi-passi"></a>

- **Configura:** scopri le opzioni comuni in [“Personalizzazione di Starlight”](/it/guides/customization/).
- **Naviga:** configura la tua barra laterale con la guida [“Navigazione laterale”](/it/guides/sidebar/).
- **Componenti:** scopri schede incorporate, tabulazioni e altro nella guida [“Componenti”](/it/components/using-components/).
- **Distribuisci:** pubblica il tuo lavoro con la guida [“Distribuisci il tuo sito”](https://docs.astro.build/it/guides/deploy/) nella documentazione di Astro.

## Aggiorna Starlight <a id="aggiorna-starlight"></a>

Starlight è un’integrazione Astro. Puoi aggiornarlo e aggiornare altri pacchetti Astro eseguendo il seguente comando nel tuo terminale:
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

Consulta il [changelog di Starlight](https://github.com/withastro/starlight/blob/main/packages/starlight/CHANGELOG.md) per un elenco completo delle modifiche apportate in ogni versione.
## Risoluzione dei problemi di Starlight <a id="risoluzione-dei-problemi-di-starlight"></a>

Usa le pagine di riferimento della [configurazione del progetto](/it/reference/configuration/) e della [configurazione frontmatter della singola pagina](/it/reference/frontmatter/) per assicurarti che il tuo sito Starlight sia configurato e funzionante correttamente.
Consulta le guide nella barra laterale per aiutarti ad aggiungere contenuti e personalizzare il tuo sito Starlight.
Se la tua risposta non può essere trovata in questa documentazione, visita la [documentazione completa di Astro](https://docs.astro.build/it/) per la documentazione completa di Astro.
La tua domanda potrebbe trovare risposta comprendendo il funzionamento generale di Astro, sotto questo tema Starlight.
Puoi anche controllare eventuali [problemi noti di Starlight su GitHub](https://github.com/withastro/starlight/issues) e ottenere aiuto nel [Discord di Astro](https://astro.build/chat/) dalla nostra comunità attiva e amichevole! Pubblica domande nel nostro forum `#support` con il tag “starlight” o visita il nostro canale dedicato `#starlight` per discutere degli sviluppi attuali e di altro ancora!