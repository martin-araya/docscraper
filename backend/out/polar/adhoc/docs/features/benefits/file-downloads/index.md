---
title: File Downloads benefit - Polar
source_url: https://polar.sh/docs/features/benefits/file-downloads
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:39.835681Z'
content_hash: 05005b06c71082cee5de91bfdeb1d8191cf88270164bb1d86b018c29164a5320
breadcrumbs: []
parent: null
order: 81
license: null
---

Benefits

# File Downloads benefit <a id="page-title"></a>

Sell digital files: upload them to a benefit, manage versions and access, and handle files flagged by the malware scan.
A **File Downloads benefit** gives customers access to files you upload to Polar: ebooks, design assets, installers, any file type. Customers download them from the Customer Portal.
## What the customer gets <a id="what-the-customer-gets"></a>
Every enabled file in the benefit, each with a personal, signed download link that expires. Files you add later become available to existing customers too.

## Create it <a id="create-it"></a>

<!-- tab: CLI -->

```bash
polar benefits create --data '{
  "type": "downloadables",
  "description": "Design kit",
  "properties": { "files": ["<file_id>"] }
}'
```
<!-- tab: Prompt -->

```text
Create a File Downloads benefit called "Design kit" with my uploaded file design-kit.zip in my Polar sandbox organization.
```

### Upload through the API <a id="upload-through-the-api"></a>
Uploads are multipart, straight to storage:

1. [Create the file](/docs/api-reference/current/files/create-file) with `service: "downloadable"`, its `name`, `mime_type`, `size` and `upload.parts`, one entry per chunk. The response holds a presigned URL per part.
2. `PUT` each part to its URL and keep the returned `ETag`.
3. [Complete the upload](/docs/api-reference/current/files/complete-file-upload) with the parts and their ETags.
Then pass the file’s `id` in `properties.files`. A benefit needs at least one file.

## Options <a id="options"></a>

| Dashboard | API property | Default |
|---|---|---|
| Uploaded files, in order | `properties.files` | Required, at least one |
| Enabled toggle per file | `properties.archived` (`{ "<file_id>": true }` disables a file) | All enabled |

## Manage files <a id="manage-files"></a>
Open the benefit in **Catalog** → **Benefits** to manage its files:

- **Rename:** click the file name and edit it inline.
- **Reorder:** drag files into the order customers should see.
- **Download** or **Copy SHA256 Checksum:** from the file’s menu. Share the checksum so customers can verify their download.
- **Disable:** turn off the file’s toggle. It disappears from every customer’s downloads, including existing customers. Turn it back on to restore access.
- **Delete:** from the file’s menu.

> [!NOTE]
> Deleting a file removes it for every customer who has the benefit, and can’t be undone. Disable the file instead if you might need it again.
Adding a file or enabling one gives every current holder of the benefit access to it.
To see how often each file was downloaded, check the **Downloaders** and **Downloads** columns on the benefit’s page. From the CLI, `polar benefits files <benefit_id>` lists `downloads` and `downloaders` per file. Your agent can do the same with `benefits_files`.

## Customer experience <a id="customer-experience"></a>
After paying, the customer finds the files on the checkout confirmation page and in the [Customer Portal](/docs/features/customer-portal/introduction), where they can download them for as long as they hold the benefit.

## Revocation <a id="revocation"></a>
When the benefit is revoked, for example when a subscription ends, the files disappear from the customer’s portal and new download links stop being issued.

## Visibility <a id="visibility"></a>
Always visible. Customers download the files from the portal, so this benefit can’t be hidden.

## Flagged files <a id="flagged-files"></a>
Polar scans every uploaded file for malware. If a scan detects a threat, the file gets a **Malicious file detected** badge in your dashboard and every member of your organization receives an email.

> [!NOTE]
> **Customers lose access to flagged files.** A flagged file is hidden from the Customer Portal and can no longer be downloaded, by your customers or by you. Other files in the benefit aren’t affected.
Most detections are false positives on legitimate software, often unsigned installers, packed executables or tools that modify other programs. Start by finding out which case you’re in:

1. **Check the detection.** The email names the detected threat. Copy the file’s checksum from its menu and look it up on a multi-engine scanner such as [VirusTotal](https://www.virustotal.com) to see which antivirus engines flag it.
2. **If the file may really be infected,** rebuild it on a clean machine, upload the new version and delete the flagged file. Every upload is scanned again.
3. **If you believe it’s a false positive,** report the file to the antivirus vendors that flag it through their false positive forms. Signing your executables with a code signing certificate also makes false positives less likely. Once a vendor clears the file, upload it again.
4. **Contact [Polar support](mailto:support@polar.sh)** with the file name and checksum. Polar can request a review of the scan result from its malware scanning provider.

> [!NOTE]
> Uploading the exact same file again usually gets it flagged again, until the antivirus vendors have updated their detections.

## Learn more <a id="learn-more"></a>

| Resource | Description |
|---|---|
| [Manage benefits](/docs/features/benefits/introduction) | Attach, update, delete and grant benefits |
| [Benefits](/docs/concepts/benefits) | How grants and revocation work |
| [Create File API](/docs/api-reference/current/files/create-file) | Start a multipart upload |
| [List Benefit Files API](/docs/api-reference/current/benefits/list-benefit-files) | Download statistics per file |
| [`polar files`](/docs/integrate/cli/reference/files) | List and delete uploaded files |
