---
title: Discover location
source_url: https://cal.com/docs/features/discover
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.977068Z'
content_hash: 4c099149a8bc1c9c9d2c4319654301bd68559d227aa1f15979fce24e8fadb837
breadcrumbs: []
parent: null
order: 526
license: null
---

# Discover location

> Set your business address for Discover so clients can find you by neighborhood, while your public profile shows only your neighborhood and city.

Discover is Cal.com's marketplace, where clients browse local businesses and book their services. To place your business on Discover, you give a business address. Cal.com uses it to work out which neighborhood you're in, but your street address is never shown publicly.

> [!NOTE]
>
> Discover isn't available to Platform managed users. If your account is managed through Cal.com Platform, you'll see **Discover isn't available for this account** when you try to publish a Discover listing or save a Discover business profile. Any personal listings you previously published won't appear on public Discover pages or in Discover search results.

![The My business settings page showing the error Discover isn't available for this account next to the Save business profile button](https://mintcdn.com/calcom/6mcIlrotJh_T8vcI/images/discover/platform-managed-account.png?fit=max\&auto=format\&n=6mcIlrotJh_T8vcI\&q=85\&s=cf868f8ee9e1657385aeff5ef4c24dda)

## Organization roles and Discover

If you belong to an organization, your organization role controls which Discover entry points you see. In the organization's **Roles & permissions** settings, **Discover** > **View** ("View Discover and its settings") is the `discover.read` permission.

When your role doesn't grant this permission, Cal.com hides:

| Surface | What's hidden |
| - | - |
| Navigation | **Discover** in desktop and mobile navigation, and the **Discover** section in **Settings**. |
| Publishing prompts | Invitations on **Links** and event type pages, the **Payment** tab tip, and the prompt to publish after saving with payments enabled. |
| Booking link rows | Discover actions for publishing, editing and removing listings. |
| Cal Events | Discover-specific publishing labels and links. The publish button reads **Publish**, not **Publish on Discover**. |
| Discover home | Opening the Discover home page (`/discover`) while signed in shows a "page not found" error. |

Default roles and existing custom roles keep this permission. Visitors who aren't signed in and users outside an organization aren't affected.

> [!NOTE]
>
> Apart from the Discover home page, this permission controls visibility. Each page still applies its own access checks, and removing the permission doesn't unpublish existing listings.

![The Scheduling coordinator custom organization role with Discover expanded and View, described as View Discover and its settings, unchecked](https://mintcdn.com/calcom/HB4r1qbr1fstTbHW/images/discover/organization-role-discover-read.png?fit=max\&auto=format\&n=HB4r1qbr1fstTbHW\&q=85\&s=48321c02cff7e7b95c6115b939d5f69f)

![An organization member's Links page with no Discover navigation item and no Discover publishing actions in a booking link's menu](https://mintcdn.com/calcom/HB4r1qbr1fstTbHW/images/discover/restricted-role-links.png?fit=max\&auto=format\&n=HB4r1qbr1fstTbHW\&q=85\&s=4e69e551cda5c43a5df2b3bec90cc44a)

## Where Discover works

Discover lists businesses wherever they are, not just in cities with their own Discover pages. The **Listing checklist** doesn't require an address in a particular city.

On the Discover home (`/discover`), start with **Browse by category**, browse rows such as **Popular** and **Top rated on Cal Discover**, or scroll to **Browse by place**. Its country tabs link to cities and service categories. Select **Explore all of** followed by the country's name to open its country page, such as `/discover/country/united-states`.

A country page shows popular categories, providers and cities in that country. Category and subcategory pages such as `/discover/country/united-states/barbers/haircuts` narrow the results to that service in the country. To explore a single city, see [Browsing a city](#browsing-a-city).

![Browse by place on the Discover home, with the United States tab selected and links to cities, city categories and nationwide categories](https://mintcdn.com/calcom/JhoSMRJF9ygbyrWd/images/discover/redesigned-browse-by-place.png?fit=max\&auto=format\&n=JhoSMRJF9ygbyrWd\&q=85\&s=9b3b85dc5937251ec82caab19c4ada70)

![The United States Discover page with United States selected in Where and popular service categories below the search bar](https://mintcdn.com/calcom/JhoSMRJF9ygbyrWd/images/discover/redesigned-country.png?fit=max\&auto=format\&n=JhoSMRJF9ygbyrWd\&q=85\&s=1f5605191a2304132b7063445a4bfb31)

### Which services the home shows

The home shows a selection of providers. To browse more services, open **All services** from **Browse by category**.

## Set your business address

**1. Open your business details**

Go to **Settings** > **Discover** > **My Business**. New providers fill in the same fields in the **Tell us about your business** step when they first set up Discover.

During setup, Cal.com saves your business details as soon as you select **Continue** on that step. If you leave before finishing, open `/discover/onboarding` again to pick up where you left off. Your saved details are kept, and setup resumes at the opening hours step.

**2. Enter your street address**

In the **Address** field, start typing your full street address (for example, `400 Broad St, Seattle, WA 98109`) and pick it from the suggestions. Typed text that isn't picked from the suggestions can't be saved.

**3. Save**

Save your changes. Cal.com locates the address and stores the neighborhood it falls in.

If you serve clients online, select **I run an online business**. With it selected, the address is optional, but an address you enter must still be picked from the suggestions. Selecting it doesn't clear your address, so a business that meets clients in person and online can keep both: it still shows in its city, and it also appears in Discover's online searches, which aren't limited to the client's area.

![The Address field on the My Business page with the saved address 400 Broad St, Seattle, WA 98109, USA, and the I run an online business checkbox selected below it](https://mintcdn.com/calcom/VxgZ46e3W9dfB_BA/images/discover/address-field.png?fit=max\&auto=format\&n=VxgZ46e3W9dfB_BA\&q=85\&s=39ae89e522e293842c4979509b8214a4)

### Why a street address

Discover can only work out your neighborhood from a precise location. If you enter only a city, a ZIP code or a street name, Discover still counts your business in that area but doesn't give it a neighborhood. Entering a business name or picking a neighborhood from the suggestions also works.

When a street address would give your business a neighborhood, the **Listing checklist** on **My Business** shows the recommended item **A street address, so clients find you in your neighborhood**. Like the other recommended items, it counts toward your listing score but never stops you from publishing.

**Profile photo** is a recommended item too, so a listing without one can still be published. To save **My Business**, or the **Tell us about your business** step, you still need a profile photo, but the one already on your Cal.com account counts.

![The Listing checklist on the My Business page, with five required items followed by the recommended items, starting with Profile photo and ending with A street address, so clients find you in your neighborhood](https://mintcdn.com/calcom/dCsNhwrxHUxDBXyg/images/discover/listing-checklist.png?fit=max\&auto=format\&n=dCsNhwrxHUxDBXyg\&q=85\&s=e3377ed2faa2d8d3ec6043fa3356c298)

> [!NOTE]
>
> Neighborhoods are only available in Discover regions that have a neighborhood map. In Seattle, the map covers the city limits, so a business in a nearby city such as Burien or Shoreline is shown with its city only, whatever address it gives.

### When you don't need a website

If your in-person business has a saved address and a matched Google place with at least one review, the **Website, Instagram or booking page** item on your **Listing checklist** is complete, even without a website or social page. This item is also complete if Discover finds your public Facebook page during business research and the page shows at least one review or recommendation. Your Facebook page can count even if you haven't added a website or social link and your business has no address.

This item doesn't stop you from publishing. A service published while it isn't done can still appear on Discover's category and city pages and in the Cal.com assistant's search results, and search engines can still index your profile. See [Search engines and link previews](#search-engines-and-link-previews). The other required checklist items still need to be done before you can publish.

![The My Business page for Fade House Ballard, with Website, Instagram or booking page marked Done on the Listing checklist even though the Website or social page field is empty](https://mintcdn.com/calcom/fBTLNjsH7gZ8M1rD/images/discover/reviewed-google-place-checklist.png?fit=max\&auto=format\&n=fBTLNjsH7gZ8M1rD\&q=85\&s=a0e768fa83d86faecc66204f23f9ce71)

### When Discover can add your website

If you run your business as an individual, not as a team, and a website or social link is the only required checklist item you're missing, Discover may automatically add your website from your verified work email domain. It only does this if the domain's homepage names you as you're shown on Discover. Discover skips personal email providers, shared website hosts and domains that another business already uses on Discover. It never replaces a link you've added.

## Import your business details

When you set up Discover, choose **Import my business details** to fill in your business information from your website. Cal.com reads the home page and linked services and about pages for services and business photos. If the site doesn't list services in structured data, Cal.com can identify them from the page text. Prices and session lengths are kept only when the site states an exact amount or length; ranges and “from” prices are left out. Review the imported details and choose which services to create before publishing.

![The Publish your services step showing three imported coaching services with their prices and session lengths, checkboxes to choose which to create, and a Create selected services button](https://mintcdn.com/calcom/0oz-J2WD7k8GyjAa/images/discover/imported-services.png?fit=max\&auto=format\&n=0oz-J2WD7k8GyjAa\&q=85\&s=a43724daa03cc98802ed0337c4a5b0b7)

Sales previews use the same website import for services. For their photos, they consider both Google Maps and your website, prioritizing real photos of you, your team, your space or your work over stock images, logos and flyers. If the preview's uploaded business data includes a **Facebook** page link, its public bio can fill a missing website description, and its profile picture can be used when the website's logo is missing or unusable. Sales previews don't import Facebook posts or photo albums.

During full business research, Discover also checks your public Facebook page when your website or Google Maps listing links to it, and skips pages that require signing in. It doesn't search for your page, and it skips Facebook when you already have Facebook reviews and at least three photos. If your gallery has fewer than three photos, Discover can add up to three from Facebook after photos from other sources. It can also add the page's star rating, review count and up to ten reviews with stars, separately from Google's. When your page shows a share of people who recommend you instead of stars, Discover shows that share, such as **92% recommend**, and doesn't turn it into stars. Individual recommendations without stars aren't imported.

### Claim a sales preview

When Cal.com contacts your business with a preview of its Discover page, select **Claim this page** on the preview and sign up to set up Discover. Before onboarding fills in your business details from the preview, Cal.com checks that you run the business:

* If your verified email address is at your business's website domain, such as `you@yourbusiness.com`, the claim is verified straight away.
* Otherwise, if you signed up with the verified email address that Cal.com's outreach message about the preview was sent to, such as a Gmail address, the claim is also verified straight away.
* If neither applies, you verify the claim with a code Cal.com texts to the phone number on the preview.

## Profile photo and business photos

When you save **My Business**, or the **Tell us about your business** step when you set up Discover, Cal.com checks each new **Profile photo** and business photo before storing it:

* **Inappropriate content.** A profile photo or business photo that may contain adult, violent or racy content is refused, with a message such as **Your profile picture can't be used because it may contain inappropriate content**.
* **Not a photo.** A business photo that looks like a logo, illustration, cartoon, clip art, text or a screenshot is refused, with a message naming the photo, such as **Photo 2 looks like a logo, illustration or screenshot. Upload a photo of you, your team or your work instead**. Lettering in a photo that shows people or a place, such as the sign on your storefront, is fine.

Your **Profile photo** can be a logo or artwork, so it isn't checked for looking like a logo, illustration or screenshot.

Your **Profile photo** must be at least 256×256 pixels. New business photos must be at least 1000 pixels wide. The **Upload** card says **At least 1000 pixels wide, ideally 16:9**. A 16:9 aspect ratio is recommended, not required. If you pick a narrower photo, you'll see **This photo is too narrow. Use one at least 1000 pixels wide.** Only business photos are rejected for being just text or a logo on a plain background.

A business profile holds up to five business photos. In **My Business** and on your profile, you can pick several images at once: they fill the empty slots in the order you picked them, and any past the fifth photo are left out. Each image is checked on its own.

![The Photos field on the My Business page, asking for up to five photos, with a barbershop interior and a set of grooming tools in the first two slots and three empty Upload tiles](https://mintcdn.com/calcom/VxgZ46e3W9dfB_BA/images/discover/business-photos-five.png?fit=max\&auto=format\&n=VxgZ46e3W9dfB_BA\&q=85\&s=cb4459b2a36bb2f3671ee57069e457da)

When a new image is refused during upload, nothing is saved. Replace or remove the image and save again. Saving again doesn't repeat the upload checks on photos you've already saved. Photos Discover adds from your business's website go through the same upload checks, and any that fail are left out.

Direct uploads of gallery photos, avatars and service photos by instance admins go public immediately after the same size and plain-background checks. Vision still runs and its verdict (`problem`, `needsReview`, `checked`, plus `unsafeCategories` for unsafe images) is logged with the admin identity, but never refuses or flags these uploads. A Vision outage also leaves admin uploads public and logs `checked:false`. The public-photo limit still applies. Owner and team-editor uploads, HTTPS image imports from the admin gallery, and website imports keep their existing moderation rules.

> [!NOTE]
>
> On a self-hosted instance, these checks only run when `GOOGLE_CLOUD_VISION_API_KEY` is set to a Google Cloud API key with the Cloud Vision API enabled. Without it, images aren't checked for inappropriate content or for looking like a logo, illustration or screenshot, but the size and plain-background checks still run.

### Business photo review

Some business photos are saved but stay off your public profile while we review them. In **Settings** > **Discover** > **My Business**, these photos show **Pending review** until approved. Approved photos can appear on your public profile and don't show a review badge.

For owner uploads and imports, photos may need review when they might be a graphic or ad, show a document, are close to inappropriate content, or show neither people, a place nor the work of a business. A photo of your work, such as a plated dish or a groomed pet, doesn't need review just because no person appears. Direct instance-admin uploads don't enter **Pending review** from these automatic upload checks.

If a photo doesn't pass our review, it stays off your public profile and shows a **Not shown** badge with the reason:

| Badge | What it means |
| - | - |
| **Not shown: not allowed** | The image contains content that isn't allowed. |
| **Not shown: not a photo** | The image looks like a graphic, illustration or screenshot rather than a photo. |
| **Not shown: mostly text** | Text takes up most of the image, as in a flyer or price list. |
| **Not shown: unrelated** | The photo doesn't show something related to your business. |
| **Not shown: low quality** | The photo is too blurry, dark, small or cropped to make out the subject. |

To replace a photo marked **Not shown**, remove it in **My Business**, add a clear photo of your space, team or work, and save. If you see a notice about photos that didn't pass review in your own profile's **Photos** section, go to **My Business** to see which ones and replace them.

![The Photos field in My Business showing a price list marked Not shown: mostly text, a photo marked Pending review, and an approved photo with no badge](https://mintcdn.com/calcom/fxovwOmdgidocPhj/images/discover/business-photo-review.png?fit=max\&auto=format\&n=fxovwOmdgidocPhj\&q=85\&s=b7858705d4a97a83f9644dbaf6d8a52e)

### Upload photos from your profile

When you're signed in and open your own personal Discover profile, you can add business photos straight from its **Photos** section, without going to **My Business**. You see this when the profile belongs to you, not a team or organization, and you manage at least one of the services listed on it. Visitors and other signed-in users see the usual **Photos** grid.

* **No photos yet.** The **Photos** section shows upload cards, with the reminder to add up to five photos of your space or work. The first photo is the main image on your listing card.
* **One to four photos.** Your photos stay in the grid, followed by one **Upload** card for the next photo.
* **Five photos.** No upload card shows, because five is the most a business profile holds.

![The owner's Photos section with five empty upload cards and the reminder to add up to five photos. The first card says At least 1000 pixels wide, ideally 16:9](https://mintcdn.com/calcom/VxgZ46e3W9dfB_BA/images/discover/profile-photo-upload-empty.png?fit=max\&auto=format\&n=VxgZ46e3W9dfB_BA\&q=85\&s=4ea3a836f37be4cce862b713873e68e1)

Select **Upload** and pick one or more images. Each one is saved straight away and goes through the same checks as a photo saved in **My Business**. If it's refused, the message appears and your saved photos stay as they were. To remove or replace a photo, go to **Settings** > **Discover** > **My Business**.

## Opening hours

The opening hours on your Discover profile can follow one of your availability schedules. Once you save your business profile with a schedule picked, every change you make to that schedule's weekly hours, for example with **Edit availability**, shows on Discover without saving **My Business** again. Date overrides and holidays don't change the hours on Discover.

* **Picking the schedule.** When you set up Discover, or when the **Publish to Discover** dialog asks for your business profile, **When are you open?** fills your hours from the **Availability schedule** you pick, your default schedule at first. Saving shows that schedule's hours on Discover and keeps them in sync with it.
* **Once your business has hours on Discover.** **My Business** lists them under **Hours shown on Discover**. When they follow the selected schedule, the caption says so. When they don't yet, for example because your business was set up before hours followed a schedule, or you picked a different schedule, an alert such as **Working Hours has different hours** lists each day that differs, with the hours Discover shows in brackets, and the caption asks you to save. Select **Save business profile** to switch Discover to that schedule.
* **Deleting the schedule.** Discover keeps the last hours it showed, and stops following any schedule until you pick one and save **My Business**.

![On the My Business page, Hours shown on Discover lists Monday to Friday as 9:00 AM to 6:00 PM, with a caption asking you to save to show the hours from Working Hours. Below, an alert reads Working Hours has different hours and lists Monday to Friday as 9:00 AM to 5:00 PM, above the Availability schedule picker set to Working Hours](https://mintcdn.com/calcom/UuvLaN246sXYc1ZF/images/discover/opening-hours-follow-schedule.png?fit=max\&auto=format\&n=UuvLaN246sXYc1ZF\&q=85\&s=12ad04e99ccfbae2a0e5aa9b84bb3b31)

If your profile has neither saved hours nor a linked schedule, Discover can fill in your hours during its regular background updates when opening hours are the only thing missing for publication. For an individual profile, this can also happen when Cal.com reviews it for publication. The profile follows your default schedule if it's open, or the first open schedule used by one of your services. If neither is open, it uses another open schedule. For a team, Discover combines service or host schedules, falling back to members' default schedules if none are open. It uses one time zone (the business's if set, otherwise the team's when possible) and takes the earliest opening and latest closing each day. These are saved as **Venue hours** and don't sync with a schedule. Discover never replaces saved hours, even if every day is marked closed, and leaves hours blank if no applicable schedule is open.

### Opening hours or venue hours

The title of the hours card on your profile tells clients whether the hours match your booking times:

| Your hours | Card title |
| - | - |
| Follow an availability schedule | **Opening hours** |
| Don't follow a schedule, for example because you deleted it, or they were typed in or imported | **Venue hours**, with the line **Bookable times can differ, so pick one when you book.** |

Sales previews always show **Venue hours**, because their hours are researched rather than taken from a schedule. Either way, the times offered when booking are what clients can actually book.

![The Fade House Ballard Discover profile with a Venue hours card showing Monday to Friday 9:00 AM–6:00 PM in Pacific Time and the line Bookable times can differ, so pick one when you book](https://mintcdn.com/calcom/8N0zk9ptjBYFHxw6/images/discover/profile-venue-hours.png?fit=max\&auto=format\&n=8N0zk9ptjBYFHxw6\&q=85\&s=08de0c9cf15715fc3f3fd8b4ab11477b)

## What the publish dialog fills in

When you publish a service that hasn't been on Discover before, the **Publish to Discover** dialog starts with what your event type already says:

* **Category and subcategory.** If the event type's title names a service, the dialog picks its category, and its subcategory when the title says which. For example, **Classic Haircut** opens with **Hair & beauty** and **Haircuts**. If the title doesn't name a service, such as **Intro call**, choose the category yourself. The dialog never replaces a category you've already chosen, and a service that's been listed before opens with its saved category instead.
* **Business address.** If you haven't set up your business profile yet, the dialog asks for it first. When the event type has an in-person location, the **Address** field starts with that address, as long as Google recognizes its city. It never replaces an address you've typed, and if you clear it, it stays clear.
* **City.** The dialog only asks for a **City** when clients meet you in person: the event type has an in-person location with an address, or asks the booker for their address. A service whose locations are all online, such as Cal Video, Zoom, Google Meet, a meeting link or a phone call, is published without a city, and the dialog doesn't show the **City** field or **Use my location**.

You can change anything the dialog fills in before you publish.

![The Edit Discover listing dialog for an online Design discovery call service, with Category, Subcategory, Headline and Price fields and no City field](https://mintcdn.com/calcom/1s2ZYENhRViTbOkw/images/discover/edit-listing-online-no-city.png?fit=max\&auto=format\&n=1s2ZYENhRViTbOkw\&q=85\&s=b702cb79d753042a239bd64f05544825)

![The Publish to Discover dialog for a Classic Haircut service, opening with Hair & beauty already chosen as the category and Haircuts as the subcategory](https://mintcdn.com/calcom/FJ4EoM2M2NFq4A5b/images/discover/publish-dialog-category-prefill.png?fit=max\&auto=format\&n=FJ4EoM2M2NFq4A5b\&q=85\&s=85186c725fa26d776a2d67ad9a76ef04)

## Edit a published listing

You can change a service that's live on Discover without unpublishing it. The listing stays live while you edit it, keeps its place in the newest-first Discover feed, and shows your changes as soon as you save.

**1. Open the listing**

Select **Edit listing** on a published service. You'll find it:

* On the **Links** page, when you hover over the service, or as **Edit Discover listing** in the service's menu.
* In the **Publish your services** step when you set up Discover.
* Next to each of your services on your own Discover profile.

**2. Make your changes**

In the **Edit Discover listing** dialog, change the category, subcategory, headline or city. The city is only shown for services you offer in person. You can also change the service's price, unless it's set by your payment app.

**3. Save**

Select **Save**.

![The Edit Discover listing dialog for a Physiotherapy assessment service, explaining that the listing stays live while you edit it, with Category, Subcategory, Headline, City and Price fields and a Save button](https://mintcdn.com/calcom/9nvJAofmduwAlI9O/images/discover/edit-listing-dialog.png?fit=max\&auto=format\&n=9nvJAofmduwAlI9O\&q=85\&s=e959206a10385a963dac0107f0404183)

Unfinished items on the **Listing checklist** don't stop you from saving changes to a live listing. If the **A category and subcategory on every published service** or **At least one published service with a headline of 10+ characters or a description** item isn't done, its **Fix** link on **My Business** opens the edit dialog for the service that needs it.

### View a published service on Discover

On the **Links** page, a service that's published on Discover shows **View on Discover** instead of **Preview**, on the button next to the service and in its menu. It opens, in a new tab, the Discover business page the service is listed on:

| Service | Opens |
| - | - |
| Your own service | `/discover/<username>` |
| Your own service, when you're a member of an organization | `/discover/<organization>/<username>` |
| A service of a team inside an organization | `/discover/<organization>/<team>` |
| A service of a team that isn't in an organization | `/discover/<team>` |

**Copy link** still copies the service's booking link, and a service that isn't on Discover still previews its booking page.

![The Published on Discover section of the Links page, with the View on Discover tooltip over the open-in-new-tab button next to a Technical consultation service](https://mintcdn.com/calcom/1s2ZYENhRViTbOkw/images/discover/links-view-on-discover.png?fit=max\&auto=format\&n=1s2ZYENhRViTbOkw\&q=85\&s=d3f5c4303548866c28209182b714a331)

### Manage a service from your profile

On your own Discover profile, each published service shows **Edit listing** and a **…** menu beside it. The menu holds:

* **Edit link**, which opens the service's booking link settings.
* **Remove from Discover**, which takes the service off Discover. Cal.com asks you to confirm first. Your booking page stays live, and you can publish the service again at any time.

![A provider's own Discover profile, where each service shows an Edit listing button and a menu holding Edit link and Remove from Discover](https://mintcdn.com/calcom/T735i0CfpDiYGCn5/images/discover/profile-listing-menu.png?fit=max\&auto=format\&n=T735i0CfpDiYGCn5\&q=85\&s=d80994d8e05cb2a7cb9bf09b8f585595)

![The confirmation that asks Remove General consultation from Discover?, explaining that the booking page stays live, with Cancel and Remove from Discover buttons](https://mintcdn.com/calcom/T735i0CfpDiYGCn5/images/discover/profile-remove-listing-confirm.png?fit=max\&auto=format\&n=T735i0CfpDiYGCn5\&q=85\&s=bda76e26e7065c24db44b8ecc6b418e3)

If you remove your last published service, you're taken back to the Discover home page. If the service has a promotion that still renews, see [Unpublish or delete a promoted listing](#unpublish-or-delete-a-promoted-listing).

### Add a photo to a service

Each published service can have one optional photo, shown as a square thumbnail beside its name, description, price and duration. A service without a photo keeps its usual layout. The more of your services have a photo, the higher your business ranks on Discover.

On your own Discover profile, a service without a photo shows an **Add photo** tile, and the **Services** heading reads **Services with a photo rank higher and get more bookings.** Visitors don't see the empty tile.

To add a photo, select the **Add photo** tile or **Add photo** in the service's **…** menu, then pick a PNG or JPEG image of up to 5 MB. Once the service has a photo, the menu holds **Change photo** and **Remove photo** instead. A service photo goes through the same checks as a business photo, so it must be at least 256×256 pixels and can't be inappropriate or look like a logo, illustration or screenshot. See [Profile photo and business photos](#profile-photo-and-business-photos).

Adding, changing or removing a service photo counts toward the same limit as publishing and unpublishing. See [How often you can publish and unpublish](#how-often-you-can-publish-and-unpublish).

![The Services section of the Fade House Ballard profile as seen by its owner, with the hint Services with a photo rank higher and get more bookings, an Add photo tile beside Beard trim & hot shave, photos beside Skin fade and Classic haircut, and the Skin fade menu open with Change photo, Remove photo, Edit link and Remove from Discover](https://mintcdn.com/calcom/Gzm8bXSYqVNRpKmy/images/discover/profile-service-photos.png?fit=max\&auto=format\&n=Gzm8bXSYqVNRpKmy\&q=85\&s=230c65d5a599c50612718da3f74dd6ca)

### How often you can publish and unpublish

You can publish, save changes to or unpublish listings up to 10 times a minute. Publishing, saving an edit and unpublishing all count toward the same limit, across all the listings you manage, including team services. When you go over it, Cal.com doesn't make the change and shows an error such as **Rate limit exceeded. Try again in 42 seconds.** Wait that long, then try again.

## Services listed for you

Cal.com sometimes lists a booking page on Discover to help its owner get new clients nearby. If a service goes live, the email is titled **We’re now helping you get new clients on Cal.com Discover** and previews what clients will see. Your listing stays live even if you don't accept the fee terms, and bookings clients make before you accept stay free, even if they're rescheduled later.

If a service is missing a required item on the **Listing checklist**, Cal.com keeps it as a draft. The email lists what's missing and links to where you can fix it. If all the services are drafts, the email is titled **We’re almost ready to help you get new clients on Cal.com Discover**. Cal.com rechecks these drafts. Once a draft has everything it needs, it goes live on its own, and you get one email naming the services that went live. Drafts of a team's services can go live the same way, but nobody is emailed about them.

You can accept the terms or take those listings down:

* **From the email.** The email has an **Accept the fee terms** button and an **Opt out of Discover** link next to **Edit your listing**. Opening either confirmation link changes nothing:

  * **Accept the fee terms** opens **Accept Discover’s fee terms?**, which shows the fee terms and links to the Discover provider terms. Select **Accept the fee terms** on that page to confirm.
  * **Opt out of Discover** opens **Opt out of Discover?**, with a single **Opt out of Discover** button. Select it to take down the services Cal.com listed for you and stop Cal.com's drafts from going live. Cal.com won't list those services again. Your booking pages and any services you listed yourself stay as they are. The page then says **Removed from Discover**.

  The page doesn't ask you to sign in. Its link works for 30 days, after which the page says **This link doesn't work**.
* **In Settings.** While a service Cal.com listed for you is live and you haven't accepted the terms, **Settings** > **Discover** > **My Business** shows an **Accept the Discover fee terms** card. Select **Accept the fee terms**. To take a service off Discover instead, remove it as usual. See [Manage a service from your profile](#manage-a-service-from-your-profile).

![The Accept Discover’s fee terms? page with the fee disclosure, a link to the Discover provider terms, and buttons to accept the fee terms or opt out](https://mintcdn.com/calcom/HI58KMqHq9AY35Ej/images/discover/fee-terms-confirm.png?fit=max\&auto=format\&n=HI58KMqHq9AY35Ej\&q=85\&s=55c6500eaf6d7c867575585dba826385)

![The Opt out of Discover? page explaining that only the services Cal.com listed will be taken down, with a single Opt out of Discover button](https://mintcdn.com/calcom/HI58KMqHq9AY35Ej/images/discover/fee-terms-opt-out.png?fit=max\&auto=format\&n=HI58KMqHq9AY35Ej\&q=85\&s=bff0593ff83da2c5c4ff506f95606d24)

![The Accept the Discover fee terms card on the My business page, saying 2 of your services were listed on Discover and charge no fee until you accept, with the fee terms, a Read the Discover provider terms link and an Accept the fee terms button](https://mintcdn.com/calcom/1aBrWGTXWpTdopzw/images/discover/fee-terms-card.png?fit=max\&auto=format\&n=1aBrWGTXWpTdopzw\&q=85\&s=b781558b43428b39c9df3f992a598309)

Once you accept, Discover's fee applies to the first completed booking of each new client Discover brings you on those services, as for any listing. See [How the price is used](https://cal.com/docs/features/discover-listed-prices.md#how-the-price-is-used).

## Booking clients through your own Discover listing

No Discover fee is charged when you book a client through your own Discover listing while signed in to Cal.com. This applies when you are:

* The organizer of the booking (for a personal or team listing).
* An accepted member of the team that owns the listing (for a team listing).

This is checked when the booking is made, so a later change to team membership doesn't add a fee to an earlier booking. Bookings made while signed out, or by a signed-in visitor outside your business, are still subject to the Discover fee. Rescheduling an existing Discover booking for a client still carries over its original fee.

## Check each listing's status

Once you've published a service, **My Business** also shows a **Your listings** card. It lists each of your own published services, and any paused for billing, with a status that says whether clients can find it on Discover. Services on team event types aren't included.

| Status | What it means | Fix |
| - | - | - |
| **Live** | Clients can find and book the service on Discover. | None needed. |
| **Paused for billing** | Your listings are paused for an unpaid Discover invoice or a missing card. | **Go to billing** opens **Settings** > **Discover** > **Billing**. |
| **Hidden from browse** | The listing has no headline and its booking link has no description, so browse and search leave it out. Your own Discover page still shows it. | **Edit listing** opens the listing so you can add a headline. |
| **Hidden from browse** | The service's title reads like a placeholder, such as **30 min meeting** or **test**, so browse and search leave it out. Your own Discover page still shows it. See [Placeholder titles](#placeholder-titles). | **Rename service** opens the event type, where you can rename it to what clients book. |
| **Not featured** | Since the date shown, Discover's daily check has found no open times in the next 14 days. Discover stops featuring you while none of your services have open times. | **Add open times** opens the event type's availability. |

If more than one applies, the card shows the first status in the table above, as it's the one blocking the service most.

You can publish a service whose booking link is hidden from your profile. It stays hidden on your Cal.com profile page, but clients can find and book it on Discover, and it stays under **Published on Discover** on your **Links** page.

![The Your listings card on the My Business page, with Signature Fade and Cut & Beard marked Live and Classic Cut marked Not featured next to an Add open times button](https://mintcdn.com/calcom/VxgZ46e3W9dfB_BA/images/discover/listing-statuses.png?fit=max\&auto=format\&n=VxgZ46e3W9dfB_BA\&q=85\&s=17e6c37e5b316a08e135bf88a4e16c57)

### Placeholder titles

Discover's home rows, category and subcategory pages, city and neighborhood pages, search and the Cal.com assistant leave out any service whose title reads like a placeholder. A business with no other services isn't shown there at all. Your own Discover profile, your organization's page and direct links to the service still show it.

Ignoring capitals and punctuation, a title is a placeholder when it:

* Has no letters, such as **04**.
* Is made only of words that repeat one letter, such as **ggg mmm**.
* Is **Test** or **Testing**, with or without one of event, meeting, service, listing or booking after it and a number at the end, such as **Test meeting** or **test 2**.
* Is **Quick chat** or **Secret meeting**.
* Is a number of minutes followed by meeting, call or chat, such as **15 min meeting** or **60 minute call**.

Titles such as **Driving test prep**, **Hearing test** or **30 min massage** aren't placeholders. Only English titles are checked. You can still publish a service with a placeholder title. To show it on browse pages, rename its event type.

![The Your listings card on the My Business page, with Skin fade and Classic haircut marked Live and a service titled 30 min meeting marked Hidden from browse, explaining that its title reads like a placeholder, next to a Rename service button](https://mintcdn.com/calcom/fD4GF4_6FC9nfHp3/images/discover/listing-status-placeholder-title.png?fit=max\&auto=format\&n=fD4GF4_6FC9nfHp3\&q=85\&s=5c4bc959f965d84b6eceadbfede0c230)

## What a promotion includes

The **Settings** > **Discover** > **Promote** page opens with a card that explains what promoting a listing gets you and how it's billed. A promoted listing leads its category on your city's Discover pages, marked **Sponsored**:

* **Top of your category and neighborhood.** The listing moves to the top of its category page, such as Barbers in Seattle, and, in cities with neighborhoods, of your neighborhood's pages too.
* **Never crowded.** Each page sells at most six promotions and shows two at a time, taking turns every minute, so each one gets the same share.
* **A report every month.** On the 1st, your billing contacts get the impressions, clicks and bookings the promotion brought in.
* **Time out is added back.** If your listing drops out of rotation, the days it was out are added to your month. See [Keep a promotion in rotation](#keep-a-promotion-in-rotation).

A promotion runs for one month, renews monthly and can be cancelled anytime. It's billed monthly. When you cancel, the listing stays promoted until the end of the month you paid for and isn't charged again.

![The Promote page for Fade House Ballard, with the Be the first business clients see card listing four benefits and the terms Runs for one month, Renews monthly and Cancel anytime, beside three photos, above the Skin fade, Beard trim & hot shave and Classic haircut listings](https://mintcdn.com/calcom/-xTivYFpaQWM8wa_/images/discover/promote-offer-card.png?fit=max\&auto=format\&n=-xTivYFpaQWM8wa_\&q=85\&s=4cdfe006c4d4962cf0c5896cb9e2aec5)

## Which listings can be promoted

A promotion shows on Discover's pages for your listing's category and city, and on your neighborhood's pages if you have a neighborhood.

On **Settings** > **Discover** > **Promote**, you can promote a published listing only if the Discover city pages it would be promoted on actually show it. Otherwise its row says **Only in-person listings shown on a Discover city's pages can be promoted.** This is the case when:

* The listing is in a category with no city pages, such as an online one, or your business is neither in a Discover city nor in a city with [pages of its own](#pages-for-other-cities).
* It's **Hidden from browse** because it has no headline and its booking link has no description. See [Check each listing's status](#check-each-listings-status).
* Your business is more than 10 miles from a Discover city's center, because that city's pages only show businesses within that distance. For example, a barber in SeaTac can't be promoted on the Seattle pages. If your business has no map location, the listing's city must be the Discover city itself.

In a city with pages of its own, such as Austin or Portland, a listing is promoted on the city's category page, such as `/discover/city/portland/barbers`, as long as the listing's **City** field is set to that city and your business is within 30 miles of the city's center. The promotion only shows while that category page exists, which takes at least three listings in the category in that city. These cities have no neighborhood pages, so there's no neighborhood placement. Promotions cost the same monthly price in every city.

If you try to buy a promotion for a listing that's too far out anyway, Cal.com refuses with **Your business is too far from the city center to show on its Discover pages, so it can't be promoted there**.

## Keep a promotion in rotation

Every six hours, Discover checks each running promotion against the listing as it is now:

* **Your business changes neighborhood.** If you change your address, the promotion moves with you to the new neighborhood's pages and stays in rotation. If your business no longer has a neighborhood, the promotion stays on the city's category page only.
* **Your listing isn't ready.** The promotion goes out of rotation until your **Listing checklist** is complete again. Its row on **Promote** links to the checklist.
* **The promotion's pages no longer show the listing.** If you hide its booking link, remove its headline and description, change its category, or move your business out of the city's area, the promotion goes out of rotation. The checklist can't fix this: undo the change to put it back, or select **Cancel promotion** to stop the next charge.

![The Promote page with a promoted Skin fade listing that renews on Nov 3, 2026, and a Classic haircut listing out of rotation because it no longer shows on the pages its promotion was bought for, next to a Cancel promotion button](https://mintcdn.com/calcom/sZB1mo4DKKomYDDd/images/discover/promote-out-of-rotation.png?fit=max\&auto=format\&n=sZB1mo4DKKomYDDd\&q=85\&s=7334f6710d63c914ae1903fc9cec9c57)

When the listing can show on its pages again, the promotion goes back into rotation at the next check. The time it was out is added to your paid month, so your next charge moves back by the same amount.

## Unpublish or delete a promoted listing

A promotion on Discover is a monthly subscription that you manage in **Settings** > **Discover** > **Promote**. What happens to it depends on whether you unpublish the listing or delete it.

**Unpublishing doesn't end a promotion.** The listing and its promotion stop showing on Discover straight away, but the promotion keeps billing every month until you cancel it. When you unpublish a listing whose promotion still renews, Cal.com warns you with **Removed from Discover, but still promoted** and an **Open Promote** button.

![The Links page after a promoted Classic haircut service is removed from Discover, with the warning Removed from Discover, but still promoted and an Open Promote button](https://mintcdn.com/calcom/AFrg2VEkVqUFaklp/images/discover/unpublish-promotion-warning.png?fit=max\&auto=format\&n=AFrg2VEkVqUFaklp\&q=85\&s=8c1e48949b4708584148dd5d44b263b3)

The listing stays on the **Promote** page, marked as unpublished, so you can still cancel it:

* If it still renews, select **Cancel promotion**. It won't renew, and the month you've already paid for isn't refunded.
* If you've already cancelled it, it ends when the month you paid for does.

To promote the listing again, publish it on Discover again first.

![The Promote page with an unpublished listing whose promotion isn't showing anywhere and keeps billing every month, next to a Cancel promotion button](https://mintcdn.com/calcom/AFrg2VEkVqUFaklp/images/discover/promote-unpublished-listing.png?fit=max\&auto=format\&n=AFrg2VEkVqUFaklp\&q=85\&s=2c754f85d7800126ac98aa4f29c75a67)

**Deleting stops the renewal for you.** When you delete the event type behind a promoted listing, or delete your Cal.com account, Cal.com first cancels the renewal of the promotions it removes, the same as **Cancel promotion**. You aren't charged again, and the month you've already paid for isn't refunded.

## Join the promotion waitlist

Each category has six promoted slots in each neighborhood. When they're all taken, the **Promote** page offers **Join the waitlist** instead of a buy button. Joining is free.

While you wait, the listing shows **On the waitlist** with a **Leave the waitlist** button, which takes the listing off the waitlist.

![The Promote page with a Color & gray blending listing in Capitol Hill, Seattle, marked On the waitlist next to a Leave the waitlist button](https://mintcdn.com/calcom/JuXxgpkUolJ0bdu5/images/discover/promotion-waitlist.png?fit=max\&auto=format\&n=JuXxgpkUolJ0bdu5\&q=85\&s=f916d9cc364c6a2421cbef1c0be79261)

When a slot opens, and your listing is still published with every required item on the **Listing checklist** done:

* The listing's row on **Promote** shows the **Promote for** button with the monthly price again.
* Discover checks the waitlist once a day and emails you that a promoted slot opened for the service. The email's **Promote now** button opens the **Promote** page.
* You get one email for each slot that opens. Everyone waiting for the same slot is emailed at the same time, and the slot goes to whoever buys it first.

For a team business, these emails, and the ones below, go to the team's owners.

## When a promotion stops showing

Every six hours, Discover checks each promoted listing. A promotion is taken out of rotation, and stops showing on Discover, when a required item on your **Listing checklist** isn't done, or when the listing no longer appears on the pages the promotion was bought for. That happens if the listing was unpublished, lost its headline and description, moved to another category, or your business moved outside the area those pages cover.

When a promotion goes out of rotation, Cal.com emails you once to say it has stopped showing. The email:

* Lists the checklist items to finish, or says the listing no longer appears on the pages it was promoted on.
* Has an **Open the checklist** button, which opens **My Business**.
* Says the promotion keeps renewing until you fix the listing or cancel the promotion on the **Promote** page. If you've already cancelled it, the email says instead that it won't renew or charge you again.

Once the listing is fixed, the next check puts the promotion back in rotation and adds the days it was out back to your month, by moving your next charge later by the same amount.

## Publish a team service

If your role on a team lets you edit the team's event types, you can publish the team's event types to Discover too, and edit, unpublish, promote and set a new-client discount on their listings. Team owners and admins have this permission by default, and a custom role has it when it grants editing event types. Creating a team event type isn't enough on its own: a member whose role can't edit the team's event types can't manage its listing, and the team's listings don't appear on their **My Business** stats or **Promote** page.

A team listing is judged on the team's own business profile, not on yours. Team business profiles can't be set up in Cal.com: to get one for your team, email Cal.com support at the address shown in the warning below.

Until the team has a business profile, its published listings still show on Discover's category and city pages, but Discover doesn't feature them and doesn't let search engines index their pages. Cal.com tells you this in two places:

* Before you publish, the **Publish to Discover** dialog shows the warning **This team listing won't be featured**. The same warning appears in the **Edit Discover listing** dialog. It doesn't stop you from publishing.
* After you publish, the service's row on the **Links** page shows a **Not featured** badge. Hover over it to see the same explanation.

![The Publish to Discover dialog for a team's Strength coaching session, with the warning This team listing won't be featured explaining that the team needs a business profile and that the listing still shows on category and city pages](https://mintcdn.com/calcom/1af6dn2TGkhvYsYv/images/discover/team-listing-not-featured-warning.png?fit=max\&auto=format\&n=1af6dn2TGkhvYsYv\&q=85\&s=3f36123f7a78af50fe3ac3d98e8e057f)

![A published team service on the Links page with a Not featured badge, and the tooltip that explains why the team listing isn't featured](https://mintcdn.com/calcom/1af6dn2TGkhvYsYv/images/discover/team-listing-not-featured-badge.png?fit=max\&auto=format\&n=1af6dn2TGkhvYsYv\&q=85\&s=81ad5f30bffb3c8ea698387a9f9aadf6)

This badge is separate from the **Not featured** status in the **Your listings** card, which only covers your own services.

## How Discover orders listings

Discover's browse pages and the Cal.com assistant show the best bookable businesses first. Discover gives each business a score out of 100:

| Signal | Points |
| - | - |
| Your **Listing checklist** score | Up to 40 |
| Every required checklist item is done, apart from the business address | 20 |
| At least one of your services isn't marked **Not featured** by the daily check for open times | 20 |
| Your Cal.com rating | Up to 20 |

Your rating is weighed as if you also had three reviews of 3.5 stars, so a single 5-star review doesn't put you at the top of a page. Ratings imported from Google, Yelp or Trustpilot don't count.

Discover groups scores into fixed 10-point bands. For example, scores of 50 and 59 share a band, and a score of 49 falls in the band below. Within each band, businesses are ordered by distance from the client when Discover knows their location, then newest first. Sponsored businesses still lead the pages they're promoted on.

To move up, finish the items on your **Listing checklist** and keep open times on your services.

### Available today filter

On category, neighborhood and city category pages, clients can pick **Available today** or **Available this week** under **Availability**. Discover then shows only businesses with an open time before the end of the day, or the end of the seventh day, in the city's time zone.

Clients who know which day they want can choose one of the next seven days from **Pick a day** under the same options. Discover then shows only businesses with an open time on that day, in the city's time zone.

The filter applies after the page's other filters. Discover checks the first service of each business that matches them, and shows only that service on the card. It checks the 12 highest-ranked matching businesses, so a higher score also makes your business more likely to appear under this filter.

## What clients see

Your street address isn't shown anywhere on Discover. Instead:

* Your profile's **Location** card shows your neighborhood and city, such as **Capitol Hill, Seattle**, or just your city if you don't have a neighborhood. The map on the card searches for that same neighborhood and city, not your address.
* Listing cards show the same neighborhood and city, and clients can filter search results by neighborhood.
* On service results maps, pins are approximate: they land within about 100 m of your address, so a business run from home is shown near the house, not on it. [City and neighborhood maps](#neighborhood-maps) show your neighborhood instead.
* The business details Discover publishes for search engines include only your city, plus your neighborhood's name on your profile. See [Search engines and link previews](#search-engines-and-link-previews).
* The preview shown while you set up your business shows only your city.

![A public Discover profile whose Location card shows Queen Anne, Seattle and a map of the neighborhood instead of a street address](https://mintcdn.com/calcom/hukTmM5O_G6gERXx/images/discover/public-profile-location.png?fit=max\&auto=format\&n=hukTmM5O_G6gERXx\&q=85\&s=ce6b3fd51b681d711ed1a3c6c29b2008)

## Manage your Cal.com reviews

Go to **Settings** > **Discover** > **My Business** and scroll to **Reviews**, below **Business profile**. Your Cal.com reviews appear newest first, with the client's first name, star rating, date and any feedback. Select **Show more reviews** to see older reviews when available.

* **Reply:** Select **Reply**, write your response and select **Post reply**. Each review can have one public reply, shown beneath it on your Discover profile as **Response from** followed by your business name.
* **Edit:** Select **Edit reply**, change your response and select **Post reply** again.
* **Delete:** Select **Delete reply** to remove your response from both My Business and your public profile. This doesn't delete the client's review.

![The Reviews section on My Business for Cedar Wellness Studio, showing a public reply with Edit reply and Delete reply controls, and Reply and Report controls on other reviews](https://mintcdn.com/calcom/GhPm0kCLVIB5m_DC/images/discover/review-management.png?fit=max\&auto=format\&n=GhPm0kCLVIB5m_DC\&q=85\&s=f85df933d3ef4f76fa33ecb3e5bb5ae2)

### Report a review

Select **Report** on the review, choose a reason (**Left by mistake**, **Not one of my clients**, **Offensive or abusive** or **Something else**), add optional details and select **Submit report**.

The review is marked **Reported** while Cal.com's team checks it. Reporting doesn't immediately remove the review. If the team keeps it, it shows **Kept after review** and you can't report it again.

![The Report this review dialog with Left by mistake selected as the reason, optional details filled in and a Submit Report button](https://mintcdn.com/calcom/GhPm0kCLVIB5m_DC/images/discover/review-report-dialog.png?fit=max\&auto=format\&n=GhPm0kCLVIB5m_DC\&q=85\&s=280ccb8a030b5b6784912d3060a62b0f)

> [!NOTE]
>
> These tools apply to your own business profile, not team businesses or reviews imported from Google, Yelp or Trustpilot.

### How clients are asked for a review

Two hours after a booking made through Discover ends, Cal.com emails the client to ask for a review. Each star rating in the email opens the review form with that rating picked. Bookings made through your share kit links are asked too.

Each booking is asked once, and only its first attendee. No request is sent if the booking was cancelled or rescheduled, has already been rated, or you or the client were marked as a no-show. If the event type already texts attendees through an active workflow and the client gave a phone number, the request is also sent by text, using your SMS credits.

Cal.com sends each client at most one rating request per business in a 365-day period. The same limit applies whether the client books through Discover or books directly with a business that has opted in to requests for direct bookings.

You can't turn off review requests for Discover bookings in **Settings** > **Discover** > **My Business**. Clients can stop them with the unsubscribe link in the email.

By default, bookings made outside Discover aren't asked for a review. To ask every client who books one of your listed services, go to **Settings** > **Discover** > **My Business** (for your own business profile), select **Ask every client for a rating, not just Discover clients**, and select **Save business profile**:

* **Listed services only.** Only bookings for event types with a published Discover listing receive a request. Unlisted event types aren't included.
* **Same timing and checks.** Requests go out two hours after the booking ends under the same conditions, including SMS when enabled by a workflow and respecting unsubscribes. For bookings made outside Discover, the email and text thank the client for booking with your business without mentioning Discover.
* **New bookings only.** Turning this on applies to bookings confirmed from that point onward, not earlier ones. Turning it off stops any scheduled requests for non-Discover bookings that haven't been sent yet.

![The Business profile settings on My Business showing the unchecked Ask every client for a rating, not just Discover clients option below Email Discover clients a week later to book again, above the Save business profile button](https://mintcdn.com/calcom/1x8SBDzqKTpKx14I/images/discover/all-booking-review-requests.png?fit=max\&auto=format\&n=1x8SBDzqKTpKx14I\&q=85\&s=0fc5248ecb33e82a97917debf64bf1e8)

For 30 days after Cal.com sends the review request, clients can reopen the link in the email or text without signing in. To edit their review, they can change the rating or comment and select **Submit feedback** again. The form starts with the rating from the link and a blank comment, so submitting without a comment removes the previous one. **Delete my rating** removes the rating and comment immediately. It can't be undone, but clients can rate the booking again if it's still eligible. After 30 days, the link can no longer change or delete an existing rating.

![The Discover review form with the fourth rating option selected, a blank comment field, and buttons labeled Submit feedback and Delete my rating](https://mintcdn.com/calcom/1od01pCnvxrpaim5/images/discover/edit-or-delete-rating.png?fit=max\&auto=format\&n=1od01pCnvxrpaim5\&q=85\&s=80ec8e3f48006c5d5293fcb814be183c)

## When your rating shows

Discover shows a review source's rating, stars and reviews only once that source has at least three reviews, so one mistaken rating doesn't define your business:

* **Cal.com.** The ratings clients leave after booking you and any other Cal.com reviews on your profile count together. Until there are three, your profile shows no Cal.com rating or Cal.com reviews, and your map pins, the Cal.com assistant's listing cards, **Top rated**, and the details Discover gives search engines, show no rating for you. Your provider cards can still show a rating from another source. See [Ratings on provider cards](#ratings-on-provider-cards).
* **Google, Yelp, Trustpilot and Facebook.** A source's rating card shows once that rating comes from at least three reviews on the platform. Its reviews are listed on your profile once at least three of them are on Discover. The **Facebook** rating card links to your Facebook page, and individual reviews say they're from Facebook.
* **Review source filter.** It only offers the sources whose reviews are listed. For example, **Facebook** appears once at least three Facebook reviews and at least three reviews from another source are listed on your profile.

Discover can import Google ratings and reviews for a published service listing even if the owner hasn't finished setting up their Cal.com account.

![The Reviews section of a public Discover profile with a Facebook rating card, the Facebook source filter selected, and three reviews attributed to Facebook](https://mintcdn.com/calcom/XutJCXC231FGElsZ/images/discover/profile-facebook-reviews.png?fit=max\&auto=format\&n=XutJCXC231FGElsZ\&q=85\&s=59712cc56434df5f992a6e9ca62fc6e4)

When every review you have is held back, your profile's **Reviews** section says **Ratings show once a business has 3 reviews.** A business with no reviews at all shows no **Reviews** section.

![A public Discover profile for Balance Point Chiropractic with two Cal.com reviews, showing no rating and a Reviews section that reads Ratings show once a business has 3 reviews](https://mintcdn.com/calcom/KfbGtWFTqD3rvVcI/images/discover/profile-reviews-below-minimum.png?fit=max\&auto=format\&n=KfbGtWFTqD3rvVcI\&q=85\&s=ab6d1ff667e0950a4e6eef4ac05c9d9c)

### Ratings on provider cards

The provider cards on the Discover home and on browse and city pages show one rating, with its stars and number of reviews, below the location:

* Your Cal.com rating, once it has at least three reviews.
* Otherwise, your Google, Yelp, Trustpilot or Facebook rating that has the most reviews, among those with at least three and with stars. A Facebook recommendation share never shows on the card. The card doesn't say which platform the rating comes from.
* When no source has at least three reviews, the card shows **New** instead.

![Three barber cards on the Seattle barbers page: Capitol Hill Clippers rated 4.8 (24), Steel Comb Barbershop rated 4.6 (128) with no source label, and Sharp Lines Studio with a New badge](https://mintcdn.com/calcom/7FClHPE9dwCErhZI/images/discover/provider-card-ratings.png?fit=max\&auto=format\&n=7FClHPE9dwCErhZI\&q=85\&s=1c2f1bde02ad2d94120308e02b3acedf)

This fallback only applies to provider cards. Sorting by **Highest rated**, the **Top rated** section and the details Discover gives search engines still use only your Cal.com rating.

## Upcoming events on your profile

Your live public Cal Events automatically appear in an **Upcoming events** section below your services. You don't need to publish them to Discover separately, and no extra permission or setting is needed. This covers events owned by a team or organization, and personal events of hosts who are accepted members of a team or organization. Personal events of hosts who aren't a member of any team or organization aren't shown on Discover. It lists up to six events, soonest first, each with its date and time. Selecting an event opens its event page, where clients register.

To put a draft event live, publish it from your events list or the event editor. For a public draft, the button reads **Publish on Discover**. A private draft, or a personal draft of a host who isn't a member of any team or organization, shows **Publish** instead, and the event stays off Discover once it's live.

![The event editor for a public draft Cal Event, Ballard Running Club Meetup, with a Draft badge and a Publish on Discover button next to Save](https://mintcdn.com/calcom/rFCYrfAz335pGjNl/images/discover/cal-event-publish-on-discover.png?fit=max\&auto=format\&n=rFCYrfAz335pGjNl\&q=85\&s=2ab3da3baca10a81f6e9c2c7dd1829c2)

Private (unlisted), draft, cancelled and past events aren't shown. Set an event to **Private** to remove it from Discover. If you have more than six, **See all events** opens your full events listing. A service that's also one of the listed events shows once, under **Upcoming events**, instead of under your services too. With no upcoming public events that can be shown on Discover, the section doesn't appear.

![Live public Cal Events listed automatically under Upcoming events on a business's Discover profile, with each card showing the event's date, time and location](https://mintcdn.com/calcom/L3LfcSxohmcVE439/images/discover/profile-automatic-events.png?fit=max\&auto=format\&n=L3LfcSxohmcVE439\&q=85\&s=3def4297cb7334e1a6c19041a364c8ff)

### On an organization's page

An organization's Discover page, which lists its members who publish on Discover, shows an **Upcoming events** section below its members. It lists up to six upcoming public Cal Events, soonest first, from the organization itself, its sub-teams and its members. Events are listed under the same conditions as on a profile. If there are more than six, **See all events** opens the organization's events page, which lists them all.

![The Upcoming events section of the Fade District organization's Discover page, below its members, with a See all events button and cards for the Fade District Open House, a Beard Care Workshop and other events run by the organization, its team and its members, each showing its date, time and location](https://mintcdn.com/calcom/zN1HaDhIyvg5SBYp/images/discover/org-upcoming-events.png?fit=max\&auto=format\&n=zN1HaDhIyvg5SBYp\&q=85\&s=d17a04063d3d5adc493c7fe3dbc86c00)

### On the Discover home

The Discover home focuses on booking services. It doesn't show events. Business profiles can still show upcoming public Cal Events.

## Searching near a place

Use the Discover search bar to find a service:

* **What**: type what you're looking for, such as “haircut”, or select a category or subcategory. Selecting a business or service suggestion opens its page directly. When **What** is empty, select the first option, **Anything**, to immediately see results for every service that matches your **Where** and **When** choices.
* **Where**: choose **Use my location**, a city, a country or **Anywhere**.
* **When**: choose **Today** or **This week**, a time of day, or both. Leave it open if you're flexible.

Before you type in **Where**, **Use my location** appears at the top of the list. Selecting it asks your browser for location access, looks up your city, sets **Where** to that city and moves to **When**. Cal.com only requests your location when you select **Use my location**. Your browser sends your coordinates to BigDataCloud to find your city, and only the city name reaches Cal.com. If location access is denied, times out or your city can't be determined, the panel shows an error and suggests typing a city instead.

![The Discover search bar with the Where panel open, showing Use my location (Find services around you) at the top of Suggested places above Anywhere, United States, Seattle and other cities](https://mintcdn.com/calcom/qrpUAUp83v5ROMAC/images/discover/search-where-use-my-location.png?fit=max\&auto=format\&n=qrpUAUp83v5ROMAC\&q=85\&s=6b28ccc9e3fee6d1876572252e917320)

Select **Search** to see matching services. A search opens a results page such as `/discover/services/nearby?near=anywhere&q=haircut`, rather than starting a chat. To ask a question in your own words, [open the Cal.com assistant](#ask-from-a-discover-page).

When you type a city in **Where**, suggestions from Google Places appear after Discover's own matches and can include cities without a Discover city page. Choose a suggestion and select **Search** to find services near that city. The results page keeps the city selected in **Where**.

To browse without a search, open **Services** (`/discover/services`) and select a category. A category hub such as `/discover/services/barbers` shows providers and, when available, links to subcategories and to city pages.

![The Discover home with Where, When and What search fields above the Browse by category tiles](https://mintcdn.com/calcom/JhoSMRJF9ygbyrWd/images/discover/redesigned-home.png?fit=max\&auto=format\&n=JhoSMRJF9ygbyrWd\&q=85\&s=60506c72465b929844ecfe07d76f6045)

![The Discover search bar with the What menu open and Anything listed first under Popular categories](https://mintcdn.com/calcom/9LyAHG58qGlaZHKR/images/discover/discover-search-anything.png?fit=max\&auto=format\&n=9LyAHG58qGlaZHKR\&q=85\&s=067c363dbc16f52c89db1982ab2a1c3a)

### Which area Discover uses

Discover's service category pages, and the [Cal.com assistant](#the-assistant-on-discover) when the client doesn't name a place in the chat, search near the first of these they find:

1. The place in the page's link, such as `near=seattle-wa`, so a shared link shows the same results. For the assistant, so does the Discover city page, or one of its neighborhood pages, it's opened from.
2. The place the client last picked on that device, in the **Location** filter or by asking the assistant, or a choice to search everywhere.
3. For a signed-in client, the **ZIP code** in **Settings** > **Discover** > **Browsing preferences**.
4. For the assistant only, the city the client's IP address is in, when Cal.com can tell.

With none of these, the assistant searches all of Discover.

Service results can also be scoped to a country. If no place is set, they can show providers from anywhere.

So the area a client chose last is the one Discover uses:

* When a signed-in client saves a **ZIP code** in **Browsing preferences**, the device forgets the place it remembered from the **Location** filter, and Discover searches near the new ZIP code.
* When a signed-in client picks a ZIP code in the **Location** filter, by typing it or with **Use my location**, Discover also saves it as their **ZIP code** in **Browsing preferences**. Their **Notify me when Discover launches in my area** choice stays as it was.
* A city or neighborhood picked by name, such as **Capitol Hill**, is only remembered on that device, because **Browsing preferences** stores a US ZIP code. A guest's picks are only remembered on their device too.

To stop Discover searching near a saved ZIP code, a signed-in client selects **Remove ZIP code** in **Browsing preferences**. The button only shows while a ZIP code is saved. Discover then uses the place they last picked on that device or, without one, their IP city as described above. Their **Notify me when Discover launches in my area** choice stays as it was.

![The Browsing preferences settings page with ZIP code 98101 saved, the Notify me when Discover launches in my area checkbox, and Update and Remove ZIP code buttons](https://mintcdn.com/calcom/10W1Rk349u9B8STH/images/discover/browsing-preferences-remove-zip.png?fit=max\&auto=format\&n=10W1Rk349u9B8STH\&q=85\&s=39b25a9fdf06c576c0f79db703adfc6f)

Discover never searches near the **Location** in **Settings** > **My account** > **Profile**, which is shown on your public page. When Discover is available, that field says so and links to **Browsing preferences**.

![The Location field on the Profile settings page set to Seattle, WA, with the hint Shown on your public page. Discover searches near the ZIP code in Discover browsing preferences](https://mintcdn.com/calcom/_d5AWUhfZOg7-yeo/images/discover/profile-location-discover-hint.png?fit=max\&auto=format\&n=_d5AWUhfZOg7-yeo\&q=85\&s=ab76fddaa105c02eb8995be5da8a07e5)

### How far Discover searches

When a service results page searches near a place, use the distance slider in the **Location** controls (in the sidebar on desktop or under **Filters** on mobile). The slider ranges from 25 to 675 miles in 25-mile steps and defaults to 350 miles. Results refresh when you release the slider, and the distance you choose is saved in the page's URL so you can share the same search. If no providers match, Discover may offer to [search a wider area](#when-no-providers-match).

![Discover barber results near Seattle with the distance slider set to 350 miles and endpoints labeled 25 mi and 675 mi](https://mintcdn.com/calcom/fulIY2xNOcARDuqM/images/discover/discover-radius-slider.png?fit=max\&auto=format\&n=fulIY2xNOcARDuqM\&q=85\&s=eb802faba3a4fefd2bc5c0f3bc7d0df9)

### Distance on listing cards

When a listing card shows a distance, it's measured from the business's approximate map pin, not its street address. Online listings and listings without a map location don't show a distance.

### Miles or kilometers

Discover shows distances in miles or kilometers based on the area you're searching. The URL stores the distance in miles. The Cal.com assistant uses the language Discover is shown in to choose the unit.

## Alerts for new businesses near you

If you're signed in and have a US **ZIP code** saved in **Settings** > **Discover** > **Browsing preferences** (either entered there or saved through the **Location** filter or **Use my location**; see [Which area Discover uses](#which-area-discover-uses)), Cal.com checks daily for businesses that newly joined Discover within 10 miles of that ZIP code and alerts you.

* Each message names at most two businesses, oldest first, and goes out at most once every two days by default. If more than two join nearby, the rest follow in later messages at the same interval. When no new businesses join, nothing is sent.
* Each business is announced once, when its first listing goes live; adding more services later doesn't send another alert. Your own personal business is skipped.
* The first time your saved ZIP code is checked, Cal.com starts tracking from that point without sending a message, so businesses that were already listed aren't sent as new.
* Alerts are delivered only as **In-App** notifications in the Cal.com mobile app and are on by default. They aren't sent through Agent chat or email. Selecting a notification opens the business's Discover page when one business is named, or `/discover` when two are named.

Visitors who aren't signed in, who only picked a city or neighborhood by name, or whose location is outside the US don't receive these alerts because only a saved US ZIP code is stored on your account. Selecting **Remove ZIP code** in **Browsing preferences** also stops them.

You can adjust or turn off these alerts at any time:

* **Change how often you hear about them.** Ask the assistant to change your nearby-business alerts (for example, to weekly or daily) to set the gap between alerts to anywhere from 1 to 30 days.
* **Turn them off.** Go to **Settings** > **My account** > **Notifications**, expand **Discover**, and turn off **In-App** for **New businesses near you**, then select **Save**. If your mobile app is connected, you can also ask the assistant to stop these alerts. Because this is a personal notification, organization notification settings don't override it and it remains visible regardless of your organization role.

## Browsing a city

Each Discover city has pages for a category (such as `/discover/city/seattle/barbers`), a neighborhood (`/discover/city/seattle/capitol-hill`) and a category within a neighborhood (`/discover/city/seattle/capitol-hill/barbers`). When more than 24 providers match, these pages show 24 at a time, with **Previous** and **Next** buttons and the page number, such as **Page 1 of 3**, below the results.

* The count above the results, such as **60 providers found**, includes every matching provider, not just the ones on the current page.
* The sidebar filters search every matching provider, not just the ones on the current page. Changing a filter goes back to the first page.
* **Previous** and **Next** keep the filters in the URL, so a filtered page can be shared at the page it's on.

![The second page of Hair & beauty in Seattle, with 32 providers found above the results, the sidebar filters, and a Previous button beside Page 2 of 2 below the results](https://mintcdn.com/calcom/aU4F5E9mMjE7xWHg/images/discover/city-page-pagination.png?fit=max\&auto=format\&n=aU4F5E9mMjE7xWHg\&q=85\&s=2cbf581a45c83c8828835ab27359009f)

> [!NOTE]
>
> Each IP address can make up to 60 requests per 60 seconds across all Discover city landing, category, subcategory and neighborhood pages, including localized URLs and prefetch requests. Requests over the limit return HTTP 429 Too Many Requests with a `Retry-After` header that gives the wait in seconds. On a self-hosted instance, this limit is enforced only when the rate limiter is configured with `UNKEY_ROOT_KEY`.

### A city's landing page

A city's landing page, such as `/discover/city/seattle`, opens directly to results for the city. The breadcrumb links back to Discover and, where available, to the country. Use the filters and map to narrow down your options, or switch between grid and list view. **More places to explore** links to related pages when available.

![Seattle Discover results with a breadcrumb linking to the United States, a map button, filters and a grid of available providers](https://mintcdn.com/calcom/JhoSMRJF9ygbyrWd/images/discover/redesigned-city-results.png?fit=max\&auto=format\&n=JhoSMRJF9ygbyrWd\&q=85\&s=417501b3ba1e3083291e5dd8519f613e)

### Prices and next openings

Some city pages show a price guide below the results, with typical prices and appointment lengths for services listed in the city. A service's price comes from its payment app or its [listed price](https://cal.com/docs/features/discover-listed-prices.md). To find an opening, use the **Availability** filter, then select a service to see its bookable times.

![The What services cost in Seattle table, showing typical prices, price ranges and appointment lengths by category](https://mintcdn.com/calcom/tE5qWrsJwuNTpULf/images/discover/city-price-guide.png?fit=max\&auto=format\&n=tE5qWrsJwuNTpULf\&q=85\&s=0006c20ec9c9bca6ab9446ba8853bda1)

### Neighborhood maps

City and neighborhood pages can show a map of businesses in the area. Select a pin to see the business's name, then select the name to open its profile. Where the map shows neighborhood outlines, select a neighborhood with its own page to browse it.

> [!NOTE]
>
> Discover uses approximate locations, not businesses' street addresses, for these pins.

### What visitors are looking for

A city's landing page can also show a section such as **People in Seattle are looking for**: services visitors asked the [Cal.com assistant](#how-the-assistant-searches-discover) for in the last 30 days that no business on the page offers yet. It points businesses at demand nobody in the city serves.

* Each row shows the service, such as **Mobile dog groomer**, and how many times it was asked for, such as **6 requests**. The section shows up to five services, the most requested first.
* A service is listed once it has been asked for at least three times in the last 30 days. Requests that differ only in capital letters or spacing count together.
* A service drops off once a listing on the page offers it: a listing in the same category with the same subcategory or, when the request has no subcategory, one whose title, headline, description or subcategory includes every word of the service.
* Selecting a service opens the steps to list your business on Discover. Visitors who aren't signed in sign up first.
* Only the short name of the service is shown, never what the visitor wrote, their name or their email.

A request counts toward one of Discover's cities when the search that found nothing looked in that city, such as Seattle for a search near Ballard. A request for anywhere else, such as a nearby town or a city outside Discover's cities, doesn't count toward any city. The section only appears when at least one service qualifies.

### Pages for other cities

A city can get its own page when it has eligible in-person services from at least three businesses. Discover uses the city selected in each service's **City** field. The address uses the city's name and may add a state or country code to distinguish cities with the same name.

City pages can link to category, subcategory and neighborhood pages, such as `/discover/city/seattle/barbers`, `/discover/city/seattle/barbers/haircuts` and `/discover/city/seattle/ballard`. A city's category and subcategory pages show only the matching services. From a general category page, look for the **by city** section to find cities that offer it.

## Sort browse results

On category and subcategory pages (including city pages), nearby services pages and city neighborhood pages, use the menu beside the results count to choose an order:

| Sort | How it orders businesses | URL parameter |
| - | - | - |
| **Recommended** | The default recommended order. | No `sort` parameter |
| **Price: low to high** | By the cheapest service matching your filters, with free services first. Prices aren't converted between currencies. | `sort=price` |
| **Highest rated** | By rating, highest first. | `sort=rating` |
| **Soonest available** | By the next known opening in the next seven days for each business's first service matching your filters. | `sort=soonest` |

Businesses without a price, rating or known opening appear last for that sort, and ties keep the recommended order. **Sponsored** cards stay ahead of the other results. **Soonest available** checks up to 48 businesses, so a business without a known opening may still have availability.

Copy the page's URL to share the sort along with your filters, for example `/discover/services/barbers?sort=price`. Changing the sort returns to the first page of results; clearing filters keeps the sort. Sorting isn't offered in the Cal.com assistant or the home page's service rows.

![A Discover Hair & beauty browse page with the sorting menu open beside the results count, offering Recommended, Price: low to high, Highest rated and Soonest available](https://mintcdn.com/calcom/wsfWRwFe0r1bldsF/images/discover/browse-sorting.png?fit=max\&auto=format\&n=wsfWRwFe0r1bldsF\&q=85\&s=5213484bb6ce4d194367dd8ee6a534c6)

## Browsing on a phone

On screens narrower than 1024 pixels, such as phones, Discover's service category pages and a city's category and neighborhood pages show the results straight under the title. Instead of the sidebar, two buttons sit above the results:

* **Filters** opens the sidebar's filters in a sheet from the bottom of the screen. While filters are on, the button shows how many. **Clear filters** at the top of the sheet turns them all off, and the button at the bottom, such as **Show 2 providers**, closes the sheet. Swiping the sheet down also closes it.
* **Map** opens **Services on the map**, with a pin for each result that has a location. The button only appears when at least one result has a location.

![The Hair & beauty page on a phone, with a Filters button showing 2 filters on and a Map button under the title, followed by 2 providers found and the first provider card](https://mintcdn.com/calcom/RzZyPQdhUUlmKc4-/images/discover/phone-browse-toolbar.png?fit=max\&auto=format\&n=RzZyPQdhUUlmKc4-\&q=85\&s=429f8bc1ac2ff51fc9b288838f766816)

![The Filters sheet on a phone, with Clear filters at the top, the neighborhood, 4 stars & up and Price filters, and a Show 2 providers button at the bottom](https://mintcdn.com/calcom/RzZyPQdhUUlmKc4-/images/discover/phone-browse-filters-sheet.png?fit=max\&auto=format\&n=RzZyPQdhUUlmKc4-\&q=85\&s=fe882559f45ea38754d0c035c18a587a)

## When no providers match

When a service category page, or a city's category or neighborhood page, has no providers to show, because of its filters or its distance, the page shows **No providers found** with a way forward instead of a dead end:

* **Clear a filter.** Up to two buttons name the filters keeping providers away, and how many providers would show without them, such as **Show 13 providers without “Available today” and “Up to \$25”**. Selecting one clears those filters and keeps the rest, including the location. Discover suggests clearing one filter where that brings providers back, and a pair of filters only when no single filter does. The suggestion that brings back the most providers comes first.
* **Search a wider area.** If Discover offers a wider search, select it to look farther from the same place.
* **Search for one.** If you have the [Cal.com assistant](#the-assistant-on-discover), this starts a chat with the service, place and filters as your message. Without the assistant, it opens the results page with the same search words and area (including the distance, if one was used), but not filters such as price or availability. A country page keeps its country, and a category booked remotely, such as **Coaching**, searches everywhere. Without the assistant, the button doesn't appear if the page didn't search for any words or if you're already on the results page.

When neither clearing filters nor widening the search would bring anyone back, only **Search for one** is offered, where available.

![An empty Health & wellness results area showing No providers found with the hint Clear a filter to see providers, or search for more, a Show 13 providers without Up to \$25 button and a Search for one button](https://mintcdn.com/calcom/CbB5rZX0JRIRX6qU/images/discover/empty-browse-suggestions.png?fit=max\&auto=format\&n=CbB5rZX0JRIRX6qU\&q=85\&s=5e6ba5c6eb3c1f07bebeb8acb821f242)

## Ask from a Discover page

Use **Search Discover** to describe what you need in your own words, such as “barber in Ballard”. If the [Cal.com assistant](#the-assistant-on-discover) is available on the page, submitting your search starts a new chat. Otherwise, it opens the Discover results page. You can also open the search with **⌘J** on Apple devices or **Ctrl+J** on other devices.

If a Discover link is out of date, use the search on the missing page to look for something similar, or select **Browse all services** when it's offered.

![A missing Discover page with a search field that reads Search: find something similar and a Browse all services button](https://mintcdn.com/calcom/iZqcZE7-8BbVvlXh/images/discover/search-missing-page.png?fit=max\&auto=format\&n=iZqcZE7-8BbVvlXh\&q=85\&s=ef600ec9456d5f43e1c7c71cb29298fe)

## The assistant on Discover

The [Cal.com assistant](https://cal.com/docs/agents.md) is available on Discover whether or not you're signed in, unless your organization has turned off Cal.ai features (see below). See [Ask from a Discover page](#ask-from-a-discover-page).

* On screens at least 800 pixels wide, the chat opens in the assistant's floating panel. On screens at least 1,024 pixels wide, you can dock it to the right side of the page. See [Dock the assistant to the right side](https://cal.com/docs/agents.md#dock-the-assistant-to-the-right-side).
* When you're signed in and have the assistant, on phones the assistant's button sits at the bottom of the screen, and **List your service** or **My business** is in the user menu at the top.

When you're signed in, the assistant searches Discover's listings for you on the web and in Slack and iMessage, and shows them as listing cards. When Discover has no listing for what you need, it looks for businesses on the web, and once you approve, it notes your request and emails your account address when a match joins Discover. On the web, it can also open a listing's booking page for you. See [How the assistant searches Discover](#how-the-assistant-searches-discover).

When you're signed in, you can check which area the assistant searches before you search. Ask it, for example "where are you searching?". It names the area and where it came from: a place picked on Discover, the **ZIP code** saved in **Browsing preferences**, or the city it guessed from your connection. It can also say it searches everywhere, or that no area is set and ask for your city or ZIP code. Asking doesn't run a search. See [Which area Discover uses](#which-area-discover-uses).

When you're signed in, you can also ask it on a Discover page to change that area, for example "search near Boulder from now on", or "search everywhere from now on". It changes it the same way as a pick in the **Location** filter, so this device remembers the place and later searches from Discover pages on this device use it:

* On the Discover home and the service pages, the page switches to the new area and its link gets the new `near` place, such as `near=boulder-co`.
* On a city or neighborhood page, whose link names its own city, the assistant opens the Discover home for the new area instead.

If the assistant can't find the place, nothing changes and it asks for a city or ZIP code. Off Discover, such as on **Home** or in Slack and iMessage, it doesn't change the area: it links you to Discover so you can change it there. Searches off Discover keep using the **ZIP code** in **Browsing preferences**. To search somewhere else just once, name the place in your question instead, for example "find me a barber in Boulder".

On a Discover page, the assistant can do everything it does elsewhere in Cal.com, such as managing your event types, availability and settings, as long as you have permission to. When you ask for something a provider could offer, such as coaching, onboarding or consulting, it searches Discover first rather than treating it as a task on your Cal.com account.

> [!NOTE]
>
> If your organization has [turned off Cal.ai features](https://cal.com/docs/features/organization-ai-opt-out.md), Discover has no assistant for you. Use the Discover search bar to find services without the assistant.

### Ask without an account

When you're signed out, Discover's search opens the same assistant panel. It finds and compares Discover listings, and reads the listings on the page you're on. It has no access to any account. Your chats are kept for 24 hours.

Some things need an account. When you ask for them, the chat shows a card with buttons to sign up or sign in:

* **Businesses from the web.** When Discover has no listing for what you need, a signed-in client also gets businesses found on the web. Signed out, the chat shows **Sign up to see businesses from the web too** instead.
* **Calls and online booking.** When you ask the assistant to call a business or book one online for you, the chat asks you to sign up first.
* **Being told about a match.** Once you approve, the assistant counts your request for a service Discover doesn't have yet, but it can't email you when a match joins. To get that email, sign up and ask again.

You can ask 5 questions a day from one connection. Each question includes up to 9 follow-up messages in the same chat; the message after that uses another question. Once all 5 are used, the chat shows **You’ve used today’s free questions**. An account with a verified email gets 30 [free questions a month](https://cal.com/docs/agents.md#free-questions-without-ai-credits).

When you sign in or sign up in the same browser, your chats move to your account's chat history. You can read them there, and start a new chat to keep going.

### When a business answers with a phone menu

When the assistant calls a business for you and reaches an automated phone menu, it listens to the whole menu, then presses the key for appointments or scheduling. If there's no such option, it presses the key for the front desk, reception or an operator, such as 0, when the menu offers one. At a language menu, it chooses English. Once a person answers, it introduces itself and books as usual.

* It never presses an option for billing, the pharmacy, prescriptions or emergencies, and never enters a number, such as an account or patient number.
* It presses at most 3 keys on a call.
* If the menu can't lead to a person, it hangs up without leaving a message, and the call ends as not answered.

### Call and booking updates in Slack, Telegram and iMessage

When you ask the assistant in Slack, Telegram or iMessage to call a business or book online for you, it replies with a link to follow the call or booking. Once the outcome is known, the assistant posts it back to the same thread, in your language, with that link:

| Outcome | Example message |
| - | - |
| Call booked | **Booked by phone: bath & brush at Paws & Suds Grooming, Thu, Nov 19, 10:00 AM PST. Did this get you the appointment you wanted? Answer here:** followed by the call link |
| Call didn't book | **The call ended: Paws & Suds Grooming didn’t book bath & brush. Details:** followed by the call link |
| No answer | **The call ended: Paws & Suds Grooming didn’t answer. Details:** followed by the call link |
| Call didn't go through | **The call to Paws & Suds Grooming didn’t go through. Details:** followed by the call link |
| Online booking booked | **Booked: bath & brush at Paws & Suds Grooming, Thu, Nov 19, 10:00 AM PST. Details:** followed by the booking link |

Times are in the business's time zone, with your own time added when your time zone is different. An online booking also posts when it needs you, such as to pick a time or approve a payment, and when it can't be booked, with the reason.

* A call posts one message. If the call is connected but it isn't clear whether it booked, it posts nothing.
* Nothing is posted for calls and bookings started on the web or by email, for an online booking you stop, or once you've disconnected that chat from Cal.com.

### When you run out of free assistant questions

If you have no AI credits and you've used this month's [free questions](https://cal.com/docs/agents.md#free-questions-without-ai-credits) with the Cal.com assistant, a chat on a Discover page offers Discover Plus instead of AI credits. The chat shows the **Keep asking with Discover Plus** card with only the Discover Plus option, which gives you 300 more questions a month.

* Subscribe, and checkout brings you back to the same chat. Once your plan is active, the assistant asks the question that ran out again, unless you've typed or sent something else meanwhile. If you leave checkout without paying, you also come back to the chat.
* You're offered Discover Plus when it's on sale and you don't have it yet. If you pay per booking, you're offered the upgrade.
* If you already have Discover Plus and have used all 330 questions, or Discover Plus isn't on sale, the chat offers AI credits instead, as it does on every page outside Discover.

## Switch from pay per booking to Discover Plus

If you pay per booking, you can switch to Discover Plus, which charges one monthly price instead of a charge for each booking, from **Settings** > **Discover** > **Browsing preferences**.

**1. Open Browsing preferences**

Go to **Settings** > **Discover** > **Browsing preferences**. Below your **Pay per booking** plan, the **Switch to Discover Plus** card shows Discover Plus with its monthly price.

**2. Select Subscribe**

Select **Subscribe** on the Discover Plus option to open checkout.

**3. Complete checkout**

After you pay, you come back to **Browsing preferences**, which shows **Activating your plan…** until Discover Plus is active. Your plan then shows as **Discover Plus**, replacing pay per booking.

The **Switch to Discover Plus** card only shows when Discover Plus is on sale and the assistant can call businesses or book online for you. If Discover Plus is still activating after a while, the page asks you to refresh it in a minute, and doesn't offer Discover Plus again in the meantime. Once you have Discover Plus, the card no longer shows.

## When a Discover Plus renewal payment fails

If your card is declined when Discover Plus renews, Discover Plus stops at the end of the month you paid for. **Settings** > **Discover** > **Browsing preferences** then shows **Your Discover Plus payment failed** with the amount that couldn't be charged. Stripe, Cal.com's payment provider, keeps retrying your card for a few weeks unless you cancel.

![Browsing preferences showing the Your Discover Plus payment failed card, which says the card couldn't be charged \$9.99 and will be retried for a few weeks unless you cancel, with a Cancel Discover Plus button](https://mintcdn.com/calcom/62idWqCdf2Ae6Oc6/images/discover/discover-plus-payment-failed.png?fit=max\&auto=format\&n=62idWqCdf2Ae6Oc6\&q=85\&s=84c12e6b64ae89e14b983abfa3ce8b65)

* **Subscribe again**: when the Discover Plus offer shows below the card, the card says you can subscribe again. Subscribing replaces the plan that didn't renew and cancels its unpaid charge, so you only pay once.
* **Cancel Discover Plus**: select **Cancel Discover Plus**, then **Cancel plan**. Discover Plus ends straight away, Stripe stops retrying your card and the unpaid charge is cancelled. You can subscribe again at any time.

## How the assistant searches Discover

When a client asks the Cal.com assistant for a service, it looks in this order and stops at the first step that finds something:

1. **Cal.com listings nearby.** If the client named a neighborhood and nothing there fits, the assistant searches the rest of the city, says that none are in that neighborhood (or, when the client asked for a time, that no one there is free then), and recommends the listings it found instead.
2. **Businesses on the web.** When Discover has no listing for the need in the client's area, the assistant searches the web there for businesses whose website gives an email address or phone number for booking an appointment. On the web, up to three show as cards under its reply.
3. **A looking-for request.** When nothing turns up, the assistant offers to note the request. Once the client approves, a signed-in client hears by email when a match joins Discover. A guest's request is counted, but no email is sent. See [Ask without an account](#ask-without-an-account).

Each search finds up to eight Cal.com listings, in Discover's usual ranking, with at most two from any one provider, so clients can compare several businesses. On the web, a reply shows the first three as listing cards.

The web search doesn't run when:

* Discover has listings for the need in the area, even if none is free at the time the client asked for.
* The client isn't signed in. The chat offers to sign up instead.
* Web search isn't set up on the Cal.com instance, or the client has reached the hourly web search limit.

### Results stay in the client's area

The assistant only recommends in-person listings within 10 miles of the client's area, and never fills a reply with listings from another city. When nothing is listed there, it says so instead, then moves on to the web search or a looking-for request as above.

* The client's area is the place they name. If they don't name one, the assistant uses the area described in [Which area Discover uses](#which-area-discover-uses).
* If the client asks for results from anywhere or online, the assistant searches all of Discover, even when it knows their area. It does the same when they chose **Show everywhere**, unless they name a place.
* A Discover city or one of its neighborhoods, such as **Ballard**, is searched around the city's center.
* Any other place, such as another city or a ZIP code, is looked up and searched around. If it can't be found, the assistant says so and asks for a nearby city or ZIP code.
* Online-only categories (**Coaching**, **Consulting & professional services**, **Online services** and **SaaS**) are searched everywhere.

Each listing card's area chip ends with the listing's distance from the searched area, such as **Queen Anne, Seattle · 2.4 mi**. For a Discover city or neighborhood, the distance is measured from the city's center. Listings without a map location, such as online businesses, show no distance.

## Compare assistant results on a map

When a search finds two or more listings, a **Show on map** button appears above the reply's listing cards. Selecting it opens **Services on the map** over the chat, with every listing the search found in a list next to a map, and a pin for each listing that has a location.

* The list shows each listing once, in the search's order, with its category, duration, price and city.
* Selecting a pin highlights its listing in the list and scrolls it into view.
* Panning or zooming the map narrows the list to the pins in view. A listing without a map location, such as an online business, always stays in the list.
* Selecting a listing opens the provider's profile and closes the map.

Pins are approximate, as on the rest of Discover. See [What clients see](#what-clients-see). A search with a single listing doesn't offer **Show on map**.

## How your profile is laid out

Your public profile shows its sections one after another, in this order, and leaves out any it has nothing for:

* **Services**: your published services. Each row shows its price and duration on one line, such as **\$55 · 45 min**, or just the duration when the service has no price.
* **Upcoming events**: your upcoming public Cal Events, shown as ticket cards. See [Upcoming events on your profile](#upcoming-events-on-your-profile).
* **Photos**: every business photo on your profile, in a grid.
* **Reviews**: your Cal.com reviews. See [When your rating shows](#when-your-rating-shows).

The bar at the top of the profile has a button for each section it shows. Selecting one scrolls to that section.

![The top of the Fade House Ballard profile on Discover, with Services, Photos and Reviews buttons in the bar, a back button before the breadcrumb Discover, Seattle, Fade House Ballard · 3 services, and a Services list showing prices and durations such as \$55 · 45 min beside the business card and opening hours](https://mintcdn.com/calcom/3HdlfOPQk4T24k1t/images/discover/profile-sections.png?fit=max\&auto=format\&n=3HdlfOPQk4T24k1t\&q=85\&s=c0b48033afa7dbc597371b2b3ceb1c8a)

On wider screens, your business card, opening hours and **Location** card sit in a column on the right that stays in view as clients scroll through your sections. On narrower screens, such as phones, your hours and location come after your reviews.

![The Fade House Ballard profile scrolled to its Photos grid and Reviews section, with the business card, opening hours and Location map still in the right-hand column](https://mintcdn.com/calcom/3HdlfOPQk4T24k1t/images/discover/profile-photos-reviews.png?fit=max\&auto=format\&n=3HdlfOPQk4T24k1t\&q=85\&s=bb000ab8ea2b74cb1451f7a967d4f88b)

The breadcrumb at the top ends with a count of what you offer, such as **3 services · 2 events**. A profile with no services or upcoming events shows no count.

A back button sits before the breadcrumb. When the client came to your profile from another Cal.com page, it takes them back to that page. When they opened your profile from another site, from a link in a new tab or by typing its address, it opens the page your profile sits under instead: your organization's Discover page, or else your city's page, such as `/discover/city/seattle`, or else the Discover home.

### View profile photos full screen

Select a photo in the **Photos** section to open it in a full-screen viewer. The counter shows your current photo and the total, such as **2 / 3**. Use the on-screen arrows on larger screens, the left and right arrow keys, or swipe on a touch screen to move between photos. Navigation stops at the first and last photo; a profile with only one photo has no navigation arrows. Select **Close** or press **Escape** to return to the profile.

![A business photo open in the full-screen Discover profile viewer, with a 2 / 3 counter, Close button and previous and next arrows](https://mintcdn.com/calcom/cxg3FjaVlGp-TykL/images/discover/profile-photo-viewer.png?fit=max\&auto=format\&n=cxg3FjaVlGp-TykL\&q=85\&s=4cea94b247e705619c7308f0cd04897e)

### Book from your profile

Your business card has a **Book** button. What it does depends on how many bookable services you have:

* **Several services.** The caption under **Book** says how many, with your lowest price, such as **3 services available · from \$40**. Selecting **Book** opens a **Services** dialog that lists each service with its price, duration and its own **Book** button. Choosing a service opens its booking calendar.
* **One service.** The caption names the service, and **Book** opens its booking calendar directly.

On phones, visitors who aren't signed in also get a **Book** bar at the bottom of the screen, which works the same way. People who manage your listings don't get a **Book** button on your profile.

![The Services dialog opened from Book on the Fade House Ballard profile, listing Beard trim & hot shave at \$40 · 30 min, Skin fade at \$55 · 45 min and Classic haircut at \$45 · 30 min, each with a Book button](https://mintcdn.com/calcom/YcSzXz11Dfk-wxJQ/images/discover/profile-services-picker.png?fit=max\&auto=format\&n=YcSzXz11Dfk-wxJQ\&q=85\&s=af1f812a15ae78a549e741696f9c24ca)

## Moving from a profile to its city

When a business is in a Discover city, such as Seattle, or in another city with [pages of its own](#pages-for-other-cities), such as Austin, its profile and service pages link back into that city instead of out to all of Discover:

* The breadcrumb at the top of the page includes the city, as in **Discover** > **Seattle** > your business name. Selecting the city opens the city's page, such as `/discover/city/seattle`.
* The category badges under your business name open that category in the same city. When the city has at least three listings in the category, the badge opens the city's category page, such as `/discover/city/seattle/sports`. Otherwise it opens the category's services page filtered to the city.

For a city other than Discover's own, the business's city is the one chosen in its listings' **City** field. When the business's address is on the map, the profile links to the nearest city with that name and pages of its own, as long as it's within 50 miles, so a business in Portland, Maine doesn't link to Portland, Oregon. When the address isn't on the map, the profile links to the city only when just one city with pages has that name.

Categories that are mostly online (**Coaching**, **Consulting & professional services**, **Online services** and **SaaS**) aren't tied to a city, so their badges always open the category's services page for all of Discover. A business in a city without pages of its own gets no city in its breadcrumb, and all of its badges open the services pages for all of Discover.

![The Search Discover button above the Discover, Seattle and Classic Cuts Georgetown breadcrumb on a public business profile](https://mintcdn.com/calcom/iZqcZE7-8BbVvlXh/images/discover/profile-city-breadcrumb.png?fit=max\&auto=format\&n=iZqcZE7-8BbVvlXh\&q=85\&s=733404810973044579ba96867313d888)

When a signed-out visitor selects **Sign in** in Discover's top bar, they come back to the page they were on after signing in, with any filters in its URL, instead of the Discover home page.

## Finish your listing reminders

If you sign up for Discover but your listing isn't ready for clients yet, Cal.com emails you a reminder to finish it. Cal.com sends at most two reminders:

* **Finish your Discover listing**, about two days after you sign up.
* **Your Discover listing is almost there**, about seven days after you sign up.

Each email lists the required checklist items your listing still misses, such as **Publish a service on Discover**, with a link to fix each one. **Finish your listing** takes you back to Discover onboarding. Cal.com skips a reminder once your listing is complete, and you can unsubscribe from these emails with the link in the email.

## Save a favorite before signing in

Visitors who aren't signed in can still select the heart on a listing card, for example on a service category or city page. Discover opens its sign-in dialog, titled **Sign in to save** followed by the business name, such as **Sign in to save Fade House Ballard to your favorites**.

![The Discover sign-in dialog over the Hair & beauty page filtered to Ballard, titled Sign in to save Fade House Ballard to your favorites, with Email and Password fields, a Continue button and Create account](https://mintcdn.com/calcom/GpgxxjwywT6MADAG/images/discover/favorite-sign-in-dialog.png?fit=max\&auto=format\&n=GpgxxjwywT6MADAG\&q=85\&s=615b63689596dd9bc44f45df3124daca)

After they sign in from the dialog, the page reloads at the same address, with its filters, and the listing is saved to their favorites. A listing they'd already saved stays saved. Closing the dialog without signing in saves nothing. To see your saved services, open **Your favorites** (`/discover/favorites`) while signed in.

![The Hair & beauty page still filtered to Ballard after signing in, with the heart on the Fade House Ballard card filled in red](https://mintcdn.com/calcom/GpgxxjwywT6MADAG/images/discover/favorite-saved-after-sign-in.png?fit=max\&auto=format\&n=GpgxxjwywT6MADAG\&q=85\&s=543f50ff1531e328d22e475852cb3832)

## Save a favorite by rating a booking

Submitting a 4- or 5-star rating after a booking automatically saves the service to **Your favorites** if the service is still published on Discover, you were the only attendee, and you're signed in to the Cal.com account linked to the booking. If you've already saved the service, it stays saved. You can remove it by selecting the filled heart on its card.

## Rebook with My providers

Cal.com sends a book-again email about a week after an eligible Discover booking ends. Select **Open my providers** in the email to see services you've booked through Discover that are still listed. They're grouped by provider, with your most recent bookings first. Select a service to book it again.

> [!NOTE]
>
> You don't need to sign in. The link is valid for 60 days, and anyone with the link can see your list, so don't share it.

If there are no services to show, you'll see **No providers to show yet**. If the link is invalid or expired, you'll see **This link has expired**. In either case, select **Browse Discover** to find services.

## Search engines and link previews

Discover's sitemap index (`/discover/sitemap.xml`) links to separate sitemaps for the main browsing pages, countries, cities, city categories, neighborhoods and profiles. City category, subcategory and neighborhood pages and country category and subcategory pages need at least three businesses to be indexed. Some pages with fewer businesses still open from a direct link.

Discover lets search engines index your public profile and includes it in the profiles sitemap, wherever your business is, once you have:

* A Discover business profile.
* A subcategory on every published service whose category requires one.
* Readable service copy on at least one published service: a description, or a headline of at least 10 characters.
* Opening hours, unless your business is online-only (no saved address).

A website or social link and open booking times in the next 14 days aren't required for search indexing, so a missing website or being fully booked for two weeks won't drop your profile from search results. Those items are still required for Discover to feature your business on the home page. A profile that doesn't meet the indexing requirements still opens from links you share, but asks search engines not to index it.

In search results and browser tabs, your profile's title names your business, its main service and its city, such as **Pocket Studio: Haircuts in Seattle**. Discover uses the most common subcategory across your published services, falling back to the category when a service has no subcategory (ties go to the first listed), and takes the city from your first in-person service. Online-only businesses omit the city, such as **Pocket Studio: Hair & beauty**, and a business whose services are only in **Other** keeps its name alone. Direct links to a single service keep their `<Service> · <Business>` title, such as **Classic Haircut · Pocket Studio**.

Your profile and your service pages also tell search engines about your business as a local business. This includes:

* Your business name, profile link and photo.
* Your listed services, with their prices when they have one.
* Your city, and your neighborhood's name if you have one. Your street address, map location, phone number and email are never included.
* Your rating and number of reviews, once you have at least three Cal.com reviews. Ratings imported from Google, Yelp or Trustpilot aren't included.

> [!NOTE]
>
> If none of your services has a city, for example because you run an online business, Discover doesn't publish these business details, because search engines need a location for a local business.

When someone shares a link to your profile or one of your services, on social media or in a chat app, the preview image is the **Post** image from your Discover share kit.

## Check your listing status

Once you've published at least one service, the **Your listings** card on **Settings** > **Discover** > **My Business** shows whether each published service is reaching clients on Discover. Each service has a status badge. If a service isn't live, the card explains why and links to the fix.

| Status | What it means | Fix |
| - | - | - |
| **Live** | Clients can find and book the service on Discover. | None needed. |
| **Paused for billing** | All your listings are paused because of an unpaid Discover invoice or a missing card. | **Go to billing** opens **Settings** > **Discover** > **Billing**. |
| **Hidden from browse** | The listing has no headline or description, so browse and search leave it out. Your own Discover page still shows it. | **Edit listing** opens the listing so you can add a headline or description. |
| **Not featured** | The service has had no open times in the next 14 days since the date shown. Discover stops featuring you while none of your services have open times. | **Add open times** opens the event type's **Availability** tab. |

When more than one issue applies, the card shows the most blocking one, in the order of the table from **Paused for billing** to **Not featured**.
