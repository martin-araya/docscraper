---
title: Routing form version history
source_url: https://cal.com/docs/features/routing-form-version-history
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.986959Z'
content_hash: f629a89ad1f1f39f3c7256b89dd344287b01d588147a9146af861ecca41e2ed7
breadcrumbs: []
parent: null
order: 545
license: null
---

# Routing form version history

> Preview and restore an earlier saved version of a routing form from Form history.

Use **Form history** to undo changes to a routing form without rebuilding it. Restoring a version changes the form's configuration, including its questions, routes, and settings. It doesn't restore submissions or bookings.

## Preview and restore a version

**1. Open Form history**

In **Routing**, open a saved form. In the editor header, open **Options** (⋯) and select **Form history**.

![Form history showing Restore this version on the creation and edit entries](https://mintcdn.com/calcom/IEwgnnEeyZU94opG/images/routing-form-version-history/form-history.png?fit=max\&auto=format\&n=IEwgnnEeyZU94opG\&q=85\&s=118e973efbe6a1fcec4b141de4bef01b)

**2. Review the changes**

Select **Restore this version** on the entry you want to restore. **Preview restore** compares the version with the current saved form. If the form has connected forms, the preview warns that linked questions may also sync to those forms.

![Preview restore dialog with a crossed-out question showing what the restore would remove](https://mintcdn.com/calcom/IEwgnnEeyZU94opG/images/routing-form-version-history/restore-preview.png?fit=max\&auto=format\&n=IEwgnnEeyZU94opG\&q=85\&s=8481df123af152a19f235ef49fddcb49)

**3. Restore the version**

Select **Restore** to apply the changes immediately. You don't need to select **Save** afterward. The editor refreshes and Form history records the restore. Select **Cancel** instead to leave the form unchanged.

> [!NOTE]
>
> If the saved form changes after you open the preview, or a change to a linked router or booking destination makes the preview stale, Cal.com doesn't apply the restore. Select **Reload**, review the updated preview, and select **Restore** again.

## When you can't restore a version

* **You don't have edit access.** Form history is available in an organization to people with access to view the form and its history. You also need permission to edit the form to preview or restore a version. Otherwise, the restore button isn't shown.
* **You have unsaved changes.** Save or discard your edits to enable the restore button.
* **The entry has no saved version.** Cal.com keeps the 50 newest saved versions per form. Older entries may still appear in history, but you can't restore them if their saved version was removed or if the entry predates version storage.
