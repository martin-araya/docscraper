---
title: Insights page permissions
source_url: https://cal.com/docs/features/insights-page-permissions
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.980487Z'
content_hash: f8cf5fab8a2a2a48b78895c550f2fbbb6b19a771f01870d5c2e1b9192e7629c8
breadcrumbs: []
parent: null
order: 533
license: null
---

# Insights page permissions

> Choose which Insights pages a custom organization role can open, and how the sidebar adapts to what each role can access.

Organizations that use **Roles & permissions** can give a custom role access to individual Insights pages. For example, you can build a role that only sees Links, Bookings, Availability and the booking and routing Insights pages, so restricted members get a focused dashboard.

## Insights page permissions

In the organization's **Roles & permissions** settings, the **Insights** section of the role editor has one permission per Insights page:

| Permission | Page |
| - | - |
| **View booking insights** | **Bookings** (`/insights`) |
| **View routing insights** | **Routing** (`/insights/routing`) |
| **View out-of-office insights** | **Out of office** (`/insights/out-of-office`) |
| **View router position insights** | **Router position** (`/insights/router-position`) |
| **View routing availability insights** | **Routing availability** (`/insights/routing-availability`) |
| **View call history insights** | **Call history** (`/insights/call-history`) |
| **View wrong routing insights** | **Wrong routing** (`/insights/wrong-routing`) |

![The Edit role sheet for the Scheduling coordinator custom role, with the Insights section expanded and only View booking insights and View routing insights checked](https://mintcdn.com/calcom/Rh0lf37N2djh7Okx/images/insights-page-permissions/role-editor-insights-permissions.png?fit=max\&auto=format\&n=Rh0lf37N2djh7Okx\&q=85\&s=82ecaa4b96d783241a7d2aa1c13011c3)

When a member's role doesn't grant a page's permission:

* The page is left out of the **Insights** menu in the sidebar.
* Opening the page directly, for example from a bookmark, shows a "page not found" error.

The **Insights** sidebar item links to the first page the role can open, and is hidden only when the role can open none of them.

> [!NOTE]
>
> The existing **Insights** > **View** permission ("View team insights") still controls access to organization-wide analytics data. The page permissions don't depend on it and don't grant it, so a role can open an Insights page without seeing organization-wide data.

Default roles and existing custom roles keep access to every Insights page. Users outside an organization aren't affected.

## Monthly digest email permission

In the **Insights** section of the team or organization role editor, **Receive monthly digest email (owners and admins only)** lets team owners and admins receive a monthly summary of the team's booking activity. It doesn't grant access to any Insights page or make other team members eligible.

The default **Owner** and **Admin** roles include this permission. Existing custom roles were granted it when it was added. To receive the digest, turn on **Monthly digest email** in **Settings** > **General**. The toggle is hidden if you don't have any eligible teams.

![The Analytics Specialist role editor with the Insights section expanded and the Receive monthly digest email permission visible](https://mintcdn.com/calcom/fYLY_o0kHpGYtocu/images/insights-page-permissions/monthly-digest-email-permission.png?fit=max\&auto=format\&n=fYLY_o0kHpGYtocu\&q=85\&s=c808ef6f6aaa8298ca40e314dc0c1190)

## How the sidebar follows a member's role

For organization members, the sidebar also hides items their role can't access:

| Sidebar item | Permission needed |
| - | - |
| **Events** | **Events** > **View** |
| **Members** (under **Organization**) | **Organization** > **List members** |
| **Teams** (under **Organization**) | **Teams** > **View** |
| **Apps** | **Apps** > **View** |
| **Routing** | **Routing forms** > **View** |
| **Workflows** | **Workflows** > **View** |
| **Discover** | **Discover** > **View**. See [Organization roles and Discover](https://cal.com/docs/features/discover.md#organization-roles-and-discover). |
| Each **Insights** page | The matching Insights page permission above |

These permissions don't change whether **Links**, **Bookings**, **Availability** and **Contacts** are shown. While the sidebar is checking a member's permissions, or if that check fails, nothing is hidden. Users outside an organization see the sidebar as before.

![The Cal.com sidebar for a member with the Scheduling coordinator role, showing Home, Links, Bookings and Insights with only Bookings and Routing under Insights](https://mintcdn.com/calcom/Rh0lf37N2djh7Okx/images/insights-page-permissions/restricted-member-sidebar.png?fit=max\&auto=format\&n=Rh0lf37N2djh7Okx\&q=85\&s=b9928c61edb368a1f80b75d4a435bfb2)
