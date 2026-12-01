---
title: Connect an Astro application to Neon - Neon Docs
source_url: https://neon.com/docs/guides/astro
tech: neon
version: adhoc
scraped_at: '2026-12-01T01:44:54.016484Z'
content_hash: 8abe560102e1f86b64406d12a80f5c8deb694ccdab21ae5da945ca315239ebc4
breadcrumbs: []
parent: null
order: 0
license: null
---

# Connect an Astro application to Neon

Connect an Astro app to Lakebase Postgres on Neon, query it in an on-demand page, develop on a branch, deploy, and add the rest of your backend
[View as Markdown](/docs/guides/astro.md)
Last updated on Nov 28, 2026
Set up your agent and follow this guide
Connect my Astro app to Neon.
Fetch https://neon.com/prompts/agent-setup.md and follow it.
Use Astro's docs MCP server (optional)
Look up Astro docs with Astro's official docs MCP server, https://mcp.docs.astro.build/mcp, if it's connected, or at https://docs.astro.build if it isn't.
Offer to connect the MCP server for later sessions, as https://docs.astro.build/en/guides/build-with-ai/ shows for my agent.
Connect your Astro app
Fetch Neon's Astro guide, https://neon.com/docs/guides/astro.md, and follow it.
Ask me before you pick or create a Neon project.
Finish by showing me the Postgres version on the running page.
If my site is static, with no adapter, and needs an API, build it on Neon Functions with https://neon.com/docs/compute/functions/frontend-api.md.
If my app needs sign-in, file uploads, long-running or scheduled work, LLM calls, or live updates, suggest the matching service from the guide's "Add more of your backend" section.
1. 

## Create an Astro app[](#create-an-astro-app) <a id="create-an-astro-app"></a>

1. Create an Astro project if you don't have one, then change into its directory. For other options, see [Install Astro](https://docs.astro.build/en/install-and-setup/) in the Astro docs.
1. Terminal
```bash
npm create astro@latest my-app -- --template minimal --install --yes
cd my-app
```

1. Astro 7 needs Node.js 22.23.4 or later. `--yes` accepts the defaults, so the command runs without prompts and also creates a git repository. New projects include an `AGENTS.md` file for AI coding agents.
2. 

## Add Neon's agent skills (optional)[](#add-neons-agent-skills-optional) <a id="add-neons-agent-skills-optional"></a>

2. If your AI coding agent doesn't have Neon's [agent skills](/docs/ai/agent-skills) yet, add them to this project. The prompt above installs them, so skip this step if you used it. From your project directory, run:
2. Terminal
```bash
npx neon@latest skills
```

2. To also connect the [Neon MCP Server](/docs/ai/neon-mcp-server), run `` npx neon@latest mcp ``.
2. Astro runs its own [docs MCP server](https://docs.astro.build/en/guides/build-with-ai/), which lets your agent search the Astro docs. The prompt above has your agent use it and offer to connect it.
3. 

## Create a Neon project[](#create-a-neon-project) <a id="create-a-neon-project"></a>

3. Skip this step if you already have a Neon project you want to use.
3. Consider picking a region that supports all Neon backend services: US East (Ohio), US East (N. Virginia), Europe (Frankfurt), or Asia Pacific (Singapore). Postgres and Managed Better Auth run in every region, while Object Storage, Neon Functions, the AI Gateway, and Realtime run in those four, with support expanding toward [all regions](/docs/introduction/regions#product-availability).
3. Install the [Neon CLI](/docs/cli/install), sign in, and create the project:
3. Terminal
```bash
npm i -g neon@latest
neon login
neon projects create --name my-app --region-id aws-us-east-2 --no-secrets
```

3. `--region-id` sets the region; pass a different one to pick another of the regions above. `--no-secrets` keeps the connection string out of the output, since the next step pulls it into your env file. Pass `--org-id` to choose the organization (find IDs with `` neon orgs list ``).
4. 

## Connect your app to the project[](#connect-your-app-to-the-project) <a id="connect-your-app-to-the-project"></a>

4. Get a `DATABASE_URL` into an env file. In development, Astro loads `.env` and `.env.local`, and the `astro:env` step below declares the variable so your server code can read it.
4. From your app's directory, link it to the Neon project (install the [Neon CLI](/docs/cli/install) and run `` neon login `` first if you haven't):
4. Terminal
```bash
neon link
```

4. `` neon link `` prompts you to pick an organization and a project, or to create a new project. It writes a `.neon` file with the project context, pins a branch (pass `--branch` to choose one), and pulls that branch's `DATABASE_URL` into `.env.local`, or into `.env` if your project already has one. It also offers to create a [`neon.ts`](/docs/reference/neon-ts) file; that's optional and covered in [Add more of your backend](#add-more-of-your-backend).
4. To skip the prompts, pass `-y` with `--org-id` and `--project-id`, or with `--org-id`, `--project-name`, and `--region-id` to create a project. Find IDs with `` neon orgs list `` and `` neon projects list --org-id <org-id> ``.
4. Astro's scaffolded `.gitignore` excludes `.env` but not `.env.local`. When `` neon link `` writes `.env.local`, it adds the file to `.gitignore`, so the connection string stays out of git. If you created `.env.local` yourself, add it to `.gitignore`. Keep `DATABASE_URL` in only one env file.
5. 

## Work on a development branch (optional)[](#work-on-a-development-branch-optional) <a id="work-on-a-development-branch-optional"></a>

5. If you linked your project's default branch, your app uses the branch where production data usually lives. That's `main` for projects created with the CLI or API, and `production` for projects created in the Console. Create a [branch](/docs/introduction/branching) for local development instead. A branch starts from its parent's data and schema with copy-on-write, so you can change it freely:
5. Terminal
```bash
neon checkout dev --create
```

5. This creates the `dev` branch, pins it in `.neon`, and pulls its `DATABASE_URL` into the same env file, so your app now uses the branch. To switch back, run `` neon checkout main `` (or `production`).
6. 

## Add the Node adapter[](#add-the-node-adapter) <a id="add-the-node-adapter"></a>

6. Astro prerenders pages at build time by default. To query the database on each request, a page has to render on demand, which needs an [adapter](https://docs.astro.build/en/guides/on-demand-rendering/). Add the Node adapter:
6. Terminal
```bash
npx astro add node
```

6. `` astro add `` installs `@astrojs/node` and adds it to `astro.config.mjs`. To do it by hand, run `` npm install @astrojs/node `` and add the adapter as shown in the next step. To deploy somewhere other than a Node.js server, see [Deploy](#deploy).
7. 

## Declare the connection string[](#declare-the-connection-string) <a id="declare-the-connection-string"></a>

7. Declare `DATABASE_URL` in `astro.config.mjs` with [`astro:env`](https://docs.astro.build/en/guides/environment-variables/), as a server secret. Server secrets aren't part of your build output, and only server code can import them:
7. astro.config.mjs
```javascript
// @ts-check
import { defineConfig, envField } from 'astro/config';
import node from '@astrojs/node';

export default defineConfig({
  adapter: node({ mode: 'standalone' }),
  env: {
    schema: {
      DATABASE_URL: envField.string({ context: 'server', access: 'secret' }),
    },
  },
});
```

7. The build doesn't need `DATABASE_URL`. Astro checks it when the server reads it, so the running app fails if it isn't set. See [Deploy](#deploy).
8. 

## Install a Postgres driver[](#install-a-postgres-driver) <a id="install-a-postgres-driver"></a>

8. Install one of these drivers. The [Neon serverless driver](/docs/serverless/serverless-driver) queries over HTTP, which suits serverless and edge hosts. On a long-running Node.js server, node-postgres or postgres.js work well too. See [Choosing your connection method](/docs/connect/choose-connection).
```bash
npm install @neondatabase/serverless
```

8. If you use node-postgres, `pg` 8.23 and later print a `` SECURITY WARNING `` for `sslmode=require`. Change it to `sslmode=verify-full` in your env file to keep the same behavior without the warning. `` neon env pull `` and `` neon checkout `` write `sslmode=require` again, so repeat the change after you run them.
9. 

## Create the database client[](#create-the-database-client) <a id="create-the-database-client"></a>

9. Create the client in `src/lib/db.ts`. It reads `DATABASE_URL` from `astro:env/server`, so import it only from server code, such as page frontmatter and endpoints:
9. src/lib/db.ts
```typescript
import { neon } from '@neondatabase/serverless';
import { DATABASE_URL } from 'astro:env/server';

export const sql = neon(DATABASE_URL);
```
10. 

## Query the database in a page[](#query-the-database-in-a-page) <a id="query-the-database-in-a-page"></a>

10. Query in a page's frontmatter, which runs on the server. If `src/pages/index.astro` is still Astro's starter page, replace it. Otherwise, add a new page such as `src/pages/neon.astro` so you don't replace one of yours. `` export const prerender = false `` makes the page render on each request:
10. src/pages/index.astro
```text
---
import { sql } from '../lib/db';

export const prerender = false;

const [row] = await sql`SELECT version()`;
const version: string = row.version;
---

<h1>Database version</h1>
<p>{version}</p>
```

10. To return data as JSON instead, query the same client from an [endpoint](https://docs.astro.build/en/guides/endpoints/), such as `src/pages/api/version.ts`, with `` export const prerender = false ``.
> [!NOTE]
>
> #### Using Astro 6?
>
> The steps are the same, with two differences. Astro 6 needs Node.js 22.12 or later, and uses `@astrojs/node` 10 (`` npm install @astrojs/node@10 ``). Stop the dev server with **Ctrl+C**. `` astro dev stop `` is new in Astro 7, and in Astro 6 it starts another dev server instead.
11. 

## Run the app[](#run-the-app) <a id="run-the-app"></a>

11. Install Astro's type checker, check types, then start the dev server:
11. Terminal
```bash
npm install -D @astrojs/check typescript
npx astro check
npm run dev
```

11. Open the URL `` npm run dev `` prints, usually [localhost:4321](http://localhost:4321). The page shows your Postgres version, confirming the connection:
```text
Database version
PostgreSQL 18.6 (fd34222) on aarch64-unknown-linux-gnu, compiled by gcc ...
```

11. When an AI coding agent runs `` astro dev `` on macOS or Linux, Astro 7 starts the server in the background. Stop it with `` npx astro dev stop ``.
## Deploy[](#deploy) <a id="deploy"></a>

Set `DATABASE_URL` everywhere your app runs. The build doesn't need it, and Astro reads it at runtime.
- Use your default branch for production. Get its connection string with `` neon connection-string main --pooled `` (or `production`), or from **Connect** in the Console.
- With the Node adapter, build the app, then start the server with `DATABASE_URL` in its environment. For example, load it from your env file with Node's `--env-file` flag:

- Terminal
```bash
npm run build
node --env-file=.env.local ./dist/server/entry.mjs
```
- To deploy to another host, swap the adapter, for example with `` npx astro add vercel ``, `` npx astro add netlify ``, or `` npx astro add cloudflare ``. See [Deploy your Astro site](https://docs.astro.build/en/guides/deploy/).
- On Cloudflare Workers, Postgres.js can't connect directly with `channel_binding=require`: sign-in fails, and the error shows as `CONNECTION_CLOSED`. Connect through [Hyperdrive](/docs/guides/cloudflare-hyperdrive), which works with Postgres.js, or use the [Neon serverless driver](/docs/serverless/serverless-driver).
- On Vercel, the [Neon integration](/docs/guides/vercel-overview) sets `DATABASE_URL` for you and can create a Neon branch for each preview deployment.

## Add more of your backend[](#add-more-of-your-backend) <a id="add-more-of-your-backend"></a>

Neon's other backend services branch with your database. Object Storage, Neon Functions, the AI Gateway, and Realtime need a project in a [supported region](#create-a-neon-project). Add a service with [`` neon config add ``](/docs/cli/config#add), then provision it with [`` neon deploy ``](/docs/cli/deploy). For example, to add an Object Storage bucket:
Terminal
```bash
neon config add bucket uploads
neon deploy
```

`` neon config add `` creates a [`neon.ts`](/docs/reference/neon-ts) file at your project root if you don't have one, installs `@neon/config` and `@neon/env`, and declares the service. `` neon deploy `` provisions it and writes its variables to `.env.local`. To read a variable in Astro, declare it in `env.schema` in `astro.config.mjs` as you did `DATABASE_URL`, import it from `astro:env/server`, and pass it to SDKs. Set it on your host too.
—
Managed Better Auth[](#managed-better-auth)
`` neon config add auth ``
[Managed Better Auth](/docs/auth/overview)
—
Object Storage[](#object-storage)
`` neon config add bucket <name> ``
[Actions](https://docs.astro.build/en/guides/actions/)
[Object Storage](/docs/storage/overview)
—
AI Gateway[](#ai-gateway)
`` neon config add ai-gateway ``
[AI Gateway](/docs/ai-gateway/overview)
—
Neon Functions[](#neon-functions)
`` neon config add function <slug> ``
`functions/`
`fetch`
[Add a backend API to a frontend app](/docs/compute/functions/frontend-api)
[Neon Functions](/docs/compute/functions/overview)
—
Realtime (beta)[](#realtime-beta)
`` neon config add realtime ``
`NEON_REALTIME_SECRET`
`NEON_REALTIME_URL`
`` context: 'client', access: 'public' ``
`astro:env/client`
[Realtime](/docs/realtime/overview)
To declare several services at once before you have a `neon.ts`, run `` neon config init --services auth,functions,realtime ``, or edit the file directly. With every service declared, it looks like this. The comments list the variables each service adds:
neon.ts
```typescript
import { defineConfig } from '@neon/config/v1';

export default defineConfig({
  auth: true, // NEON_AUTH_BASE_URL, NEON_AUTH_JWKS_URL
  buckets: {
    uploads: {}, // AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY, AWS_ENDPOINT_URL_S3, AWS_REGION
  },
  aiGateway: true, // NEON_AI_GATEWAY_TOKEN, NEON_AI_GATEWAY_BASE_URL
  functions: {
    jobs: { name: 'Jobs', source: './functions/jobs.ts' }, // NEON_FUNCTION_HOST_SUFFIX
  },
  preview: {
    realtime: true, // NEON_REALTIME_URL, NEON_REALTIME_SECRET
  },
});
```

To skip `neon.ts`, use each service's own CLI commands, such as [`` neon buckets create ``](/docs/cli/buckets) or [`` neon realtime enable ``](/docs/cli/realtime).
## Troubleshooting[](#troubleshooting) <a id="troubleshooting"></a>
—
`` [EnvInvalidVariables] The following environment variables defined in `env.schema` are invalid: - DATABASE_URL is missing ``[](#envinvalidvariables-the-following-environment-variables-defined-in-envschema-are-invalid-databaseurl-is-missing)
`DATABASE_URL`
`` neon env pull ``
`` node --env-file=.env.local ``
—
`` Cannot find module '@astrojs/node' ``[](#cannot-find-module-astrojsnode)
`astro.config.mjs`
`` npx astro add node ``
`` npm install @astrojs/node ``
—
`` Another astro dev server is already running. ``[](#another-astro-dev-server-is-already-running)
`` npx astro dev stop ``
`` npx astro dev --force ``
`` npx astro dev status ``

## Next steps[](#next-steps) <a id="next-steps"></a>

- **Create your first table:** run `` neon psql `` in your project directory to open a SQL shell on your linked branch, or use an ORM such as [Drizzle](/docs/guides/drizzle) or [Prisma](/docs/guides/prisma) to manage your schema with migrations.
- [Build a full backend](/docs/get-started/full-backend-quickstart): Postgres, Object Storage, and a Neon Function declared in one `neon.ts`.
- [Branching](/docs/introduction/branching): Give each preview deployment or pull request its own copy of your database.

## Need help?[](#need-help) <a id="need-help"></a>

Join our [Discord Server](https://neon.com/discord) to ask questions or see what others are doing with Neon. For paid plan support options, see [Support](/docs/introduction/support).