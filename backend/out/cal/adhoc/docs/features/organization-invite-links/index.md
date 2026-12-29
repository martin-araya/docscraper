---
title: Organization invite links
source_url: https://cal.com/docs/features/organization-invite-links
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.983396Z'
content_hash: b90d25707a547d61f8acf32995e0a3109a794add9bf776c968124bc75b95273d
breadcrumbs: []
parent: null
order: 539
license: null
---

# Organization invite links

> Create reusable organization invite links that pre-assign an organization role and sub-teams, then copy or revoke them from the Members page.

Organization admins can create reusable invite links that assign an organization role and add people to one or more sub-teams as soon as they join. You can create separate links for different role and team combinations, share them with multiple people, and revoke them at any time.

> [!NOTE]
>
> You need permission to invite members to the organization and to every sub-team you include in a link. To assign a custom organization role, you also need permission to change organization roles, and the role can’t include permissions beyond your own. The default **Owner** and **Admin** roles can’t be assigned through an invite link.

## Create an invite link

**1. Open the invite dialog**

Go to **Organization** > **Members** and select **Add**.

**2. Switch to Invite links**

Select the **Invite links** tab.

**3. Choose a role and sub-teams**

Under **Role**, choose **Member** or an available custom organization role. Under **Teams**, select one or more sub-teams (up to 100).

**4. Create the link**

Select **Create invite link**. The link appears in the list below with its assigned role, sub-teams, and expiration date.

![The Invite team member dialog on the Invite links tab showing Role and Teams selectors, a Create invite link button, and two active links with Copy invite link and Revoke buttons.](https://mintcdn.com/calcom/nmjsF77mFRHyt6gB/images/organization-invite-links/org-invite-links-modal.png?fit=max\&auto=format\&n=nmjsF77mFRHyt6gB\&q=85\&s=25c8796312bfdc5c9ae21c8f2dcde141)

If your organization restricts invitations to SCIM provisioning, or if invitations are paused for billing reasons, invite links can’t be created or redeemed.

## Copy and revoke links

Every organization invite link stays active for **7 days** unless you revoke it earlier. The list shows links whose sub-teams you can invite to and whose role you can assign; expired links stay listed until you revoke them.

* Select **Copy invite link** to copy the URL to your clipboard. Once a link expires, copying is turned off.
* Select **Revoke** to disable a link immediately. It disappears from the list and anyone who opens it afterward can’t join.

## What happens when someone uses a link

Organization invite links are reusable, so multiple people can join through the same link until it expires or is revoked.

* **New users**: Opening the link opens the Cal.com sign-up page. After signing up, the person joins the organization with the link’s assigned role and becomes an accepted **Member** of every selected sub-team. Any team event types configured to auto-assign to new members are assigned automatically.
* **Existing Cal.com users**: Opening the link while signed in takes them to **Teams**, where an invitation banner appears. No memberships are granted until they select **Accept invitation**. If the user already belongs to another organization, they can’t accept unless profile switching is enabled.

![The Teams page for a signed-in user showing a banner reading You have been invited to join Acme Inc with an Accept invitation button.](https://mintcdn.com/calcom/nmjsF77mFRHyt6gB/images/organization-invite-links/accept-org-invite-link.png?fit=max\&auto=format\&n=nmjsF77mFRHyt6gB\&q=85\&s=ce5fc8484c0c508c5055c2058013f7ab)

* **Existing memberships**: If someone is already an accepted member of the organization or one of the selected sub-teams, their existing role is preserved. Pending invitations to the organization or selected sub-teams are accepted.
* **Checks at redemption**: When someone uses a link, Cal.com checks that it hasn’t expired or been revoked, that the role and sub-teams still belong to the organization, that the creator still has permission to assign them, and that organization invitations are still allowed. If any check fails, no memberships are created.

Existing single-team invite links continue to work unchanged.
