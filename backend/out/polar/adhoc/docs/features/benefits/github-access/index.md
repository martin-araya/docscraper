---
title: GitHub Repository Access benefit - Polar
source_url: https://polar.sh/docs/features/benefits/github-access
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:37:06.518246Z'
content_hash: 34dcdb12828048946cbaad03e3ea2cb1784f9ecb4f9144c4f064153d53a32d55
breadcrumbs: []
parent: null
order: 82
license: null
---

Benefits

# GitHub Repository Access benefit <a id="page-title"></a>

Invite customers to a private GitHub repository when they buy, and remove them as collaborators when access ends.
A **GitHub Repository Access benefit** invites customers as collaborators on a private repository in your GitHub organization, and removes them when the benefit is revoked. Use it for sponsorware, private source code, starter kits, early access or self-hosted products.
## What the customer gets <a id="what-the-customer-gets"></a>
A collaborator invitation to one repository, with the role you chose. One benefit covers one repository. For several repositories, create a benefit per repository and attach them all to the product.

## Create it <a id="create-it"></a>
Connecting GitHub happens in the dashboard. Once it’s connected, you can also create benefits from the CLI or your agent.

### Connect GitHub <a id="connect-github"></a>

- Open **Catalog** → **Benefits**
- Click **Create Benefit** and choose **GitHub Repository Access** as the **Type**
- Click **Connect your GitHub Account** and authorize Polar’s GitHub App
- Install the app on the organization that owns the repository. If a repository is missing from the list, use the **Click here** link under it to install the app there.

> [!NOTE]
> **Why a separate GitHub App?** Managing collaborators needs a sensitive permission. GitHub Apps can’t request permissions progressively, so Polar uses a dedicated app for this benefit instead of asking every user for it at login.

### Create the benefit <a id="create-the-benefit"></a>

<!-- tab: CLI -->

```bash
polar benefits create --data '{
  "type": "github_repository",
  "description": "Private repository access",
  "properties": {
    "repository_owner": "acme",
    "repository_name": "starter-kit",
    "permission": "pull"
  }
}'
```
<!-- tab: Prompt -->

```text
Create a GitHub Repository Access benefit with read access to acme/starter-kit in my Polar sandbox organization.
```
The API needs a user token whose user connected GitHub. An organization access token can’t create this benefit. The CLI signs in as your user, so it works once you’ve connected GitHub in the dashboard. So does the MCP server, unless you connected it with an organization access token.

## Options <a id="options"></a>

| Dashboard | API property | Default |
|---|---|---|
| **Repository** (owner) | `properties.repository_owner` | Required |
| **Repository** (name) | `properties.repository_name` | Required |
| **Role** | `properties.permission` | Required |

| **Role** | `permission` |
|---|---|
| Read | `pull` |
| Triage | `triage` |
| Write | `push` |
| Maintain | `maintain` |
| Admin | `admin` |
Use **Read** unless you know you need more. Anyone with read access can still open pull requests. See GitHub’s [repository roles](https://docs.github.com/en/organizations/managing-user-access-to-your-organizations-repositories/managing-repository-roles/repository-roles-for-an-organization#permissions-for-each-role).
Repositories owned by a personal account aren’t supported. GitHub can’t give collaborators read-only access there, so they’d be able to push.

> [!NOTE]
> **Paid GitHub organizations bill per collaborator.** On a paid GitHub plan, each customer takes a seat in your organization and GitHub charges you for it. Price the product to cover that, or use an organization on GitHub’s free plan.

## Customer experience <a id="customer-experience"></a>
After paying, on the checkout confirmation page or in the [Customer Portal](/docs/features/customer-portal/introduction), the customer:

1. Clicks **Connect GitHub account** and authorizes GitHub
2. Clicks **Request my invite**
3. Accepts the invitation from GitHub
**Go to** opens the repository. **Request new invite** lets them switch to another GitHub account, or get a fresh invitation if the first one expired.

## Revocation <a id="revocation"></a>
When the benefit is revoked, Polar removes the customer as a collaborator, or cancels the invitation if they never accepted it. Changing the benefit’s repository or role moves every holder to the new one.

## Visibility <a id="visibility"></a>
Always visible. The customer has to connect their GitHub account in the portal, so this benefit can’t be hidden.

## Learn more <a id="learn-more"></a>

| Resource | Description |
|---|---|
| [Manage benefits](/docs/features/benefits/introduction) | Attach, update, delete and grant benefits |
| [Benefits](/docs/concepts/benefits) | How grants and revocation work |
| [Create Benefit API](/docs/api-reference/current/benefits/create-benefit) | Request schema for `github_repository` |
