---
title: Settings page permissions
source_url: https://cal.com/docs/features/settings-page-permissions
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.988584Z'
content_hash: 1eda1e536a03ccdae562b17774770b9b5bf62a478f8e3637e4060fc18e35cf56
breadcrumbs: []
parent: null
order: 548
license: null
---

# Settings page permissions

> Choose which settings pages a custom organization or team role can open, and how settings navigation adapts.

Organizations that use **Roles & permissions** can hide individual settings pages from a custom role. For example, an advisor role can keep its profile and availability settings without seeing developer tools, imports or team administration pages.

## Personal settings pages

These permissions are in the **Organization** section of the role editor:

| Permission | Page |
| - | - |
| **Open Import settings** | **My account** > **Import** (`/settings/import`) |
| **Open Impersonation settings** | **Security** > **Impersonation** |
| **Open Two-factor authentication settings** | **Security** > **Two-factor authentication** |
| **Open Compliance settings** | **Security** > **Compliance** |
| **Open Webhooks settings** | **Developer** > **Webhooks**, including webhook history |
| **Open OAuth settings** | **Developer** > **OAuth** |
| **Open API keys settings** | **Developer** > **API keys** |
| **Open MCP settings** | **Developer** > **MCP** |

## Team settings pages

These permissions are in the **Team** section of the role editor and apply to each team separately:

| Permission | Team page |
| - | - |
| **Open team Profile** | **Profile** |
| **Open team Roles & permissions** | **Roles & permissions** (also needs **View** under **Roles** to be listed and opened) |
| **Open team Tags** | **Tags** |
| **Open team Booking limit pools** | **Booking limit pools** |
| **Open team Settings** | **Settings** |
| **Open team Appearance** | **Appearance** (also needs **Update team** to be listed and edited) |

## What a member without the permission sees

* The page is left out of the settings sidebar, settings home, settings search and the command palette (⌘K).
* A group such as **Developer** or **Security** is hidden when none of its pages are left, and a team is hidden when none of its pages are left.
* Opening a personal page directly shows "page not found"; opening a team page directly returns to **Teams**.
* The in-app assistant does not list or link to the page.
* The server refuses the settings actions behind the page, for example listing API keys, listing webhook deliveries, turning impersonation off or setting up two-factor authentication.

> [!NOTE]
>
> Changing your own password is never hidden. Two-factor authentication that is already turned on keeps being required at sign-in; only the page that turns it on or off is hidden. OAuth sign-in for apps, API keys created while installing an app and event type webhooks keep working.

Default roles and existing custom roles keep every settings page. Users outside an organization aren't affected. Billing pages follow the **Manage billing** permission.
