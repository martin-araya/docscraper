---
title: Images in workflow emails
source_url: https://cal.com/docs/features/workflow-email-images
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.992487Z'
content_hash: 63b27feb83db3cb362f86221b4fcde38fa6e36505364d0709688389e8c57334a
breadcrumbs: []
parent: null
order: 556
license: null
---

# Images in workflow emails

> Upload a logo, banner or other picture into a workflow email step from the editor, by button, paste or drag and drop.

Workflow email steps can include images, so the reminders and follow-ups your attendees get can carry your logo, a banner or a map. You add an image straight from the email body editor: Cal.com uploads it, checks it and inserts it where you placed it.

> [!NOTE]
>
> Images are for email steps only. SMS and WhatsApp steps don't have the image button and don't accept pasted or dropped images.

## Before you start

* **A paid plan on Cal.com.** Editing the email body of a workflow step needs a paid plan. On a free plan the editor is read-only, and an upload is refused with "Images in workflow emails need a paid plan." Self-hosted instances don't need a plan.
* **Permission on team workflows.** To add images to a team's workflow, you need permission to edit that team's workflows.

## Add an image

**1. Open the email step**

Go to **Workflows**, open a workflow and select an email step on the canvas. The **Email body** editor opens in the step's drawer.

**2. Place the cursor**

Click in the email body where the image should go.

**3. Insert the image**

Use any of these:

* **Upload image:** select the upload icon in the editor toolbar, next to the link button, and choose a file.
* **Paste:** copy an image, such as a screenshot, and paste it into the body.
* **Drag and drop:** drag one or more image files onto the body. Each image lands where you drop it. Dropping onto an existing image puts the new one right after it.

![The Email body editor of a workflow email step, with the pointer on the Upload image button in the toolbar, next to the link button](https://mintcdn.com/calcom/kRze-hWUcrfCZzqg/images/workflow-email-images/email-body-upload-image-button.png?fit=max\&auto=format\&n=kRze-hWUcrfCZzqg\&q=85\&s=3166f7d8c6dd4eab2b44d2b7cd8fe766)

**4. Wait for the upload**

A spinner shows where the image will appear while it uploads, and the image replaces it when the upload finishes. Until then you can't close the step or save the workflow; Cal.com shows "Wait for the image to finish uploading."

**5. Save the workflow**

Click **Done**, then **Save**. Emails sent by the step include the image.

## How images appear in the email

* Images wider than 600 pixels are shown 600 pixels wide, with their proportions kept, so they fit common email layouts. Smaller images keep their own size.
* On narrow screens, such as phones, images shrink to the screen width and keep their proportions. An image with its own inline `style`, for example one set in an HTML body through the API, is sent with that style as written.
* To remove an image, place the cursor after it and press Backspace. Images can't be resized in the editor.
* Undo and redo work for images as they do for text.
* When you paste content copied from a document or web page, its text is kept but its images are left out. Upload those images as files instead.
* Images already in an email body, for example ones added through the API, are kept when you edit the step in the web app.

## Image requirements

| Requirement | Limit |
| - | - |
| File types | PNG, JPEG, GIF or WebP. Other formats, such as SVG, are refused. |
| File size | Up to 2 MB |
| Dimensions | Up to 40 megapixels |
| Animation | Animated images are sent as a still image of their first frame. |
| Uploads | Up to 30 images per hour |

Every image is checked for unsafe content before it's stored. Images that fail the check can't be used in workflow emails.

## What's removed when you save

When you save a workflow, from the web app, the API or a scheduling import, Cal.com cleans every email body you changed. Normal email formatting stays, including text, links, lists, tables, `class` and `title` attributes and an image's own `style`. Markup that could run code or load content Cal.com hasn't checked is removed:

* Event handlers, such as `onerror` or `onclick`, and `rel` on links.
* `javascript:` links.
* Styles that use `url()`, `expression()` or `@import`.
* `srcset`, `<picture>` and `<source>`, and images whose source isn't an `https://` URL, such as `data:` or `http:` images.
* Tags such as `<script>`, `<style>`, `<iframe>`, `<video>` and `<svg>`, together with their content.

Email bodies you didn't change are saved as they are. In SMS and WhatsApp steps, image tags are removed from a changed message and the rest of the text is kept exactly as written.

Cal.com refuses the save, and stores nothing, in these cases. Through the API, the request fails with a 400 error and the same message. In a scheduling import, only that workflow is skipped.

| Message | What to do |
| - | - |
| The email body of step N has a tag that hides most of its text… | Cleaning the body would remove more than half of its text, usually because of an unclosed or self-closed tag such as `<video/>`, `<audio/>`, `<object/>`, `<template/>` or `<iframe/>`. Close or remove the tag, then save again. |
| The email body of step N is longer than 100,000 characters. | Shorten that email body, then save again. |
| The email bodies you changed add up to more than 300,000 characters. | Shorten some of the changed email bodies, then save again. |

## Images hosted outside Cal.com

If you set the email body as HTML, use an `<img src>` tag with a fixed, publicly reachable HTTPS URL. Don't use workflow variables in image URLs or inline styles, or load images through `srcset`, `<picture>` or CSS backgrounds.

When workflow content scanning is enabled, each email step can include up to 10 distinct external image URLs. Use still PNG, JPEG, GIF or WebP images up to 2 MB and 40 megapixels. Unlike uploaded images, animated external images don't pass the check. Images that pass keep their original URLs.

The scan runs after you save. With image moderation configured, it checks external images for unsafe content and reviews text found in images, including ones you uploaded, alongside the email subject and body. The step doesn't send while the scan is pending or if it fails. Replace or remove an image that fails, then save again.

## When an image can't be uploaded

If an upload fails, the spinner is removed and a message explains why:

| Message | What to do |
| - | - |
| This image is over 2 MB. Choose a smaller one. | Compress or resize the image, then try again. |
| Use a PNG, JPEG, GIF or WebP image. | Convert the image to one of these formats. |
| This image has too many pixels. Use one under 40 megapixels. | Resize the image to smaller dimensions. |
| This image isn’t allowed in workflow emails. | The image failed the content check. Choose a different image. |
| We couldn’t check this image. Try again in a few minutes. | The content check is temporarily unavailable. Try again later. |
| Images in workflow emails need a paid plan. | Upgrade to a paid plan. |
| You don’t have permission to add images to this team’s workflows. | Ask a team admin for permission to edit the team's workflows. |
| You’ve uploaded too many images. Try again later. | Wait before uploading more images. |
| Image upload isn’t available right now. | Try again later. |

> [!TIP]
>
> If you self-host Cal.com, the **Upload image** button appears only when your deployment has image storage (`R2_ACCOUNT_ID`, `R2_ACCESS_KEY_ID`, `R2_SECRET_ACCESS_KEY`, `R2_WORKFLOW_IMAGES_BUCKET_NAME` and an `https` `R2_WORKFLOW_IMAGES_PUBLIC_BASE_URL`), image moderation (`GOOGLE_CLOUD_VISION_API_KEY`) and rate limiting (`UNKEY_ROOT_KEY`) configured. Without them, images already in an email body are still kept when you edit it.
