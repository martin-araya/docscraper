---
title: Automated plugin releases | EmDash
source_url: https://docs.emdashcms.com/plugins/creating-plugins/delegated-releases
tech: emdash
version: adhoc
scraped_at: '2026-12-01T01:53:22.039525Z'
content_hash: 298625136d54f5ebc7aaa92b7ef2d3946a49b8b1b9fbe76cf4a4b65bc3fe01b8
breadcrumbs: []
parent: null
order: 65
license: null
---

# Automated plugin releases <a id="_top"></a>

Automated releases build and publish a sandboxed plugin when you push a version tag or start a GitHub Actions workflow manually. Your [Atmosphere account](/plugins/creating-plugins/publishing/#your-atmosphere-account) continues to own the package profile and release records. GitHub identifies the approved workflow, and the release service verifies the build and writes the release through a narrow delegation. The repository does not store an Atmosphere account credential.
Use [`` emdash-plugin publish ``](/plugins/creating-plugins/publishing/#publish) for a release started from your computer. Use this guide when GitHub Actions should build and publish releases.
## Prerequisites <a id="prerequisites"></a>
[Section titled “Prerequisites”](#prerequisites)

Prepare the following before starting:
- A public GitHub repository containing a sandboxed EmDash plugin.
- `@emdash-cms/plugin-cli` installed as a development dependency. Plugins created with the CLI already include it.
- A valid [`emdash-plugin.jsonc`](/plugins/creating-plugins/manifest/) with `slug`, `publisher`, `license`, an author, and a security contact. Set `repo` to the canonical GitHub URL, or confirm the detected GitHub remote during interactive setup.
- A version in `package.json`, or in `emdash-plugin.jsonc` for a registry-only plugin.
- The Atmosphere account named by `publisher`.
- A browser that supports passkeys. Release approval requires user verification.

Run the manifest check before configuring the workflow:
*Terminal window*

```sh
pnpm exec emdash-plugin validate
```

## Set up automated releases <a id="set-up-automated-releases"></a>
[Section titled “Set up automated releases”](#set-up-automated-releases)

1. Sign in to the plugin CLI with the Atmosphere account that owns the package.

The CLI stores this local publishing session outside the project. GitHub Actions never receives it.

*Terminal window*

```sh
pnpm exec emdash-plugin login alice.example.com
```
2. Prepare the package profile and generate the workflow from the plugin directory.

The command reads the package metadata from `emdash-plugin.jsonc`. If the package profile is missing, it offers to create it. If the profile exists without delegated-release settings, it offers to add them while preserving the existing package metadata.
In a monorepo, run the command inside the plugin package or pass `` --dir <plugin-directory> ``. If the manifest does not contain `repo`, setup detects the GitHub `origin` remote and pre-fills the repository prompt.
Setup asks when a release needs approval:

Setup also asks whether releases require verifiable provenance. **Require provenance** is the default for automated releases. Choose **Allow releases without provenance** only when the same profile must also accept releases published directly from a trusted local environment.
The signed-in Atmosphere account becomes the initial approver. The profile binds the package to the canonical GitHub repository URL and records the selected provenance policy.
Run only the profile step when a workflow file already exists:

After publishing the package profile, this command shows the manual and GitHub Actions release commands.
In a non-interactive terminal, pass `--yes` to accept the default policies. Pass `` --repository <https-url> `` when neither the manifest nor Git remote supplies the repository, `` --provenance optional `` to permit releases without provenance, and `` --confirmation always `` to require approval for every release.

*Terminal window*

```sh
pnpm exec emdash-plugin release setup
```

  - **When plugin permissions increase** is the default. A release waits for approval when its declared access expands relative to the latest release.
  - **For every release** requires approval for every version.

*Terminal window*

```sh
pnpm exec emdash-plugin profile setup
```
3. Review and commit the generated workflow.
The command creates `.github/workflows/emdash-release.yml`. It does not push the file and does not replace an existing workflow unless you pass `--force`.
If the repository contains `.changeset/config.json`, interactive setup offers **Follow Changesets releases**. When Changesets releases a package containing `emdash-plugin.jsonc`, the reusable EmDash workflow publishes the same version. Connect it to the existing Changesets workflow as described below. Otherwise, the generated workflow runs for package tags matching `<slug>@<version>`. Both variants support manual runs and can be selected explicitly with `` --trigger changesets|tags|manual ``.
The workflow grants each job only its required `contents`, `id-token`, and `attestations` permissions; pins third-party Actions to full commit identifiers; runs the exact plugin CLI version that generated the file; resolves each package from its manifest; builds one plugin bundle; creates GitHub build provenance for those exact bytes; and passes both files to the EmDash release Action.
The workflow lives at the repository root and is shared by every plugin package in that repository. Running `` release setup `` from a nested package still writes `.github/workflows/emdash-release.yml` at the root.
4. Open the [release-service dashboard](https://releases.emdashcms.com/publisher) and sign in with the same Atmosphere account.
Select **Authorize publishing**. Your account provider shows the exact delegated permission. The retained grant can create package release records and upload package or listing-image blobs. It cannot create or edit package profiles, update or delete releases, or write another collection.
5. Start the release workflow.
With Changesets, merge the version pull request and let its publish job complete. The Changesets Action passes the packages it released to the reusable EmDash workflow. Ordinary npm packages are ignored; packages containing `emdash-plugin.jsonc` publish the same version to EmDash.
With the package-tag trigger, update the package version before creating the version tag. The following commands start a `1.2.3` release:

You can also select **Run workflow** on the repository’s GitHub Actions page.

*Terminal window*

```sh
git tag gallery@1.2.3git push origin gallery@1.2.3
```
6. Approve each repository ref scope on its first run.
The service verifies that the initiating package profile names the GitHub repository before creating a connection request. The Action writes a link to the GitHub job summary and waits. Open the link and confirm the repository, workflow file, branch or tag, and environment.
For a tag-triggered run, choose **All package version tags** or **Only this tag**. A manual run requests approval the first time its branch is used. Confirming another tag or branch scope adds it to the repository connection without removing existing scopes. The service stores the GitHub repository and owner IDs as well as the approved refs and environments. Later packages reuse these scopes only when their signed profiles name the same repository.
Package approvals created by older generated workflows remain limited to their original packages. The first unmatched package or ref requests a repository connection; the service does not widen an existing package approval automatically.
7. Approve the release when required.
A release that expands plugin permissions, or a profile configured for every-release confirmation, enters **Awaiting approval**. Open the approval URL from the Action output or release dashboard. Enrol a passkey if the approving account does not already have one, review the permission change, and approve or reject the release.
The default Action setting returns successfully when the release reaches **Awaiting approval**. The service workflow continues waiting for the browser decision and publishes after approval.

## Connect a Changesets workflow <a id="connect-a-changesets-workflow"></a>
[Section titled “Connect a Changesets workflow”](#connect-a-changesets-workflow)

The generated `.github/workflows/emdash-release.yml` accepts the Changesets Action published-package JSON through `workflow_call`. Add an output to the existing Changesets job, then call the EmDash workflow from a dependent job. Replace `release` and `changesets` when the existing job or step uses another ID.
Changesets Action v2 uses the `published-packages` output. Add the following job output and caller to a workflow using Changesets CLI v3:
*.github/workflows/release.yml*

```yaml
jobs:  release:    # Keep the existing runner, permissions, and steps.    outputs:      published: ${{ steps.changesets.outputs.published }}      published-packages: ${{ steps.changesets.outputs['published-packages'] }}
  publish-emdash-plugins:    needs: release    if: needs.release.outputs.published == 'true'    uses: ./.github/workflows/emdash-release.yml    with:      published-packages: ${{ needs.release.outputs['published-packages'] }}    permissions:      contents: read      id-token: write      attestations: write
```

Changesets Action v1 uses the camel-case `publishedPackages` step output. Use this expression for a workflow using Changesets CLI v2:
*.github/workflows/release.yml*

```yaml
jobs:  release:    # Keep the existing runner, permissions, and steps.    outputs:      published: ${{ steps.changesets.outputs.published }}      published-packages: ${{ steps.changesets.outputs.publishedPackages }}
  publish-emdash-plugins:    needs: release    if: needs.release.outputs.published == 'true'    uses: ./.github/workflows/emdash-release.yml    with:      published-packages: ${{ needs.release.outputs['published-packages'] }}    permissions:      contents: read      id-token: write      attestations: write
```

Keep Changesets responsible for its version pull request and package publication. The EmDash caller runs only when Changesets reports `` published: true ``. For private EmDash-only packages, set both `privatePackages.version` and `privatePackages.tag` to `true` in `.changeset/config.json`. Add unrelated private applications and test fixtures to `ignore`.
## Add another package <a id="add-another-package"></a>
[Section titled “Add another package”](#add-another-package)

Prepare the package profile from its source directory. The existing root workflow and repository connection are reused:
*Terminal window*

```sh
pnpm exec emdash-plugin profile setup --dir packages/comments
```

With Changesets, add the package to a changeset and merge its version pull request. With the package-tag trigger, update the package version and push its tag:
*Terminal window*

```sh
git tag comments@1.0.0git push origin comments@1.0.0
```

The workflow resolves `comments` to one `emdash-plugin.jsonc`, checks the selected version, and verifies that the signed profile names the connected repository before accepting artifact uploads. Duplicate package IDs and version mismatches fail before attestation.
## What the release service verifies <a id="what-the-release-service-verifies"></a>
[Section titled “What the release service verifies”](#what-the-release-service-verifies)

The service completes these checks before it writes a release:
1. The GitHub OpenID Connect (OIDC) token names an authorised repository, owner, workflow, ref, environment, commit, run, and GitHub-hosted runner.
2. The package profile exists, is signed by the publisher, contains delegated-release settings, and names the same canonical GitHub repository.
3. The requested package and version match the built plugin bundle.
4. The package checksum matches the uploaded bytes.
5. GitHub provenance covers the same bundle, repository, workflow, commit, and run.
6. The release record’s declared access matches the bundle manifest.
7. The version record does not already exist.
8. Any required passkey approval covers the exact verification result and current profile revision.

The Action requests a fresh GitHub OIDC token for each service call. Bundle and provenance files enter private transient storage only after the workflow is authorised. The service uploads verified package and image bytes to the publisher’s personal data server (PDS), creates the release record there, and exposes the verified provenance through an immutable checksum-addressed URL.
## Authority boundaries <a id="authority-boundaries"></a>
[Section titled “Authority boundaries”](#authority-boundaries)

Each credential has one job:
```mermaid
block-beta
columns 3
  h_0["<b>Credential</b>"]
  h_1["<b>Used by</b>"]
  h_2["<b>Authority</b>"]
  c_0_0["Local CLI OAuth session"]
  c_0_1["`` emdash-plugin profile setup ``"]
  c_0_2["Create or update the publisher-owned package profile after local confirmation."]
  c_1_0["GitHub OIDC token"]
  c_1_1["Release Action"]
  c_1_2["Identify one GitHub workflow run to the service. It grants no AT Protocol write access."]
  c_2_0["Release-service delegation"]
  c_2_1["Release service"]
  c_2_2["Create package release records and upload the required blobs."]
  c_3_0["Publisher application session"]
  c_3_1["Release dashboard"]
  c_3_2["Authorise workflow connections and revoke delegated publishing."]
  c_4_0["Approver session and passkey"]
  c_4_1["Approval page"]
  c_4_2["Approve or reject one checksum-bound release verification."]
  c_5_0["Cloudflare Access identity"]
  c_5_1["Service operator console"]
  c_5_2["Operate the hosted service. It does not represent a publisher or approver."]
```

| Credential | Used by | Authority |
|---|---|---|
| Local CLI OAuth session | `` emdash-plugin profile setup `` | Create or update the publisher-owned package profile after local confirmation. |
| GitHub OIDC token | Release Action | Identify one GitHub workflow run to the service. It grants no AT Protocol write access. |
| Release-service delegation | Release service | Create package release records and upload the required blobs. |
| Publisher application session | Release dashboard | Authorise workflow connections and revoke delegated publishing. |
| Approver session and passkey | Approval page | Approve or reject one checksum-bound release verification. |
| Cloudflare Access identity | Service operator console | Operate the hosted service. It does not represent a publisher or approver. |


The service stores publisher and approver state separately. Signing in to view your releases does not grant operator access, and an operator identity cannot approve a release as a publisher.
## Action behaviour <a id="action-behaviour"></a>
[Section titled “Action behaviour”](#action-behaviour)

The generated workflow uses the Action from `apps/release-action`. The Action accepts either a built bundle plus raw Sigstore provenance, or a compatibility `release-file` containing checksum-bound HTTPS artifact sources. Do not combine `release-file` with bundle or provenance inputs.
The standard generated workflow supplies these inputs. They are shown here so you can review the generated file without having to infer what each value authorizes:
```mermaid
block-beta
columns 2
  h_0["<b>Input</b>"]
  h_1["<b>Value</b>"]
  c_0_0["`service-url`"]
  c_0_1["Release-service HTTPS origin."]
  c_1_0["`publisher-did`"]
  c_1_1["DID that owns the package profile and releases."]
  c_2_0["`bundle-file`"]
  c_2_1["The single tarball produced by `` emdash-plugin release prepare ``."]
  c_3_0["`plugin-directory`"]
  c_3_1["The selected plugin’s source directory, from `steps.prepare.outputs.plugin-directory`; also used to resolve listing i..."]
  c_4_0["`provenance-file`"]
  c_4_1["Raw `bundle-path` output from `actions/attest-build-provenance`."]
```

| Input | Value |
|---|---|
| `service-url` | Release-service HTTPS origin. |
| `publisher-did` | DID that owns the package profile and releases. |
| `bundle-file` | The single tarball produced by `` emdash-plugin release prepare ``. |
| `plugin-directory` | The selected plugin’s source directory, from `steps.prepare.outputs.plugin-directory`; also used to resolve listing images when `bundle-file` is supplied. |
| `provenance-file` | Raw `bundle-path` output from `actions/attest-build-provenance`. |


The Action returns these outputs:
```mermaid
block-beta
columns 2
  h_0["<b>Output</b>"]
  h_1["<b>Meaning</b>"]
  c_0_0["`connection-url`"]
  c_0_1["Browser URL for first-run workflow approval."]
  c_1_0["`intent-id`"]
  c_1_1["Release intent identifier."]
  c_2_0["`state`"]
  c_2_1["Published, terminal, or `awaiting_approval` state."]
  c_3_0["`approval-url`"]
  c_3_1["Browser URL when passkey approval is required."]
  c_4_0["`release-uri`"]
  c_4_1["Published release AT URI."]
  c_5_0["`release-cid`"]
  c_5_1["Published release record CID."]
  c_6_0["`reason-code`"]
  c_6_1["Stable reason for a terminal intent."]
```

| Output | Meaning |
|---|---|
| `connection-url` | Browser URL for first-run workflow approval. |
| `intent-id` | Release intent identifier. |
| `state` | Published, terminal, or `awaiting_approval` state. |
| `approval-url` | Browser URL when passkey approval is required. |
| `release-uri` | Published release AT URI. |
| `release-cid` | Published release record CID. |
| `reason-code` | Stable reason for a terminal intent. |


See the [Action reference](https://github.com/emdash-cms/emdash/tree/main/apps/release-action) for optional inputs, custom URL-source workflows, polling controls, and exact output behavior.
### Listing images <a id="listing-images"></a>
[Section titled “Listing images”](#listing-images)

The Action uploads the `release.artifacts` icon, banner, and screenshots declared in `emdash-plugin.jsonc` inside `plugin-directory`. Image paths are relative to that manifest’s directory. Images must be PNG, JPEG, or WebP, at most 1 MiB each and 8192 pixels per dimension. A release can include up to eight screenshots; their order and each image’s `lang` are preserved. A declared image that cannot be read or validated fails the release before any upload. Listing images are supported when the package profile requires provenance; the package’s provenance checks still apply.
For an existing workflow, use the updated `emdash-cms/emdash/apps/release-action`; update its revision if your workflow pins it to an older commit. Root-level plugins use the default `` plugin-directory: . ``, so they need only the updated Action. For a nested plugin in a generated workflow that omits `plugin-directory`, add `` plugin-directory: ${{ steps.prepare.outputs.plugin-directory }} `` to the publish Action’s `with` block alongside `bundle-file`. For a nested plugin in a custom workflow, pass its workspace-relative source directory.
When releasing several plugins with listing images in a matrix, stagger jobs to stay within the service’s upload rate limits. A full gallery with an icon and banner makes 12 uploads plus the release-intent request per plugin. If the Action fails with `WORKLOAD_RATE_LIMITED`, rerun after the rate-limit window.
## Troubleshooting <a id="troubleshooting"></a>
[Section titled “Troubleshooting”](#troubleshooting)

### `PACKAGE_PROFILE_REQUIRED` <a id="package_profile_required"></a>
[Section titled “PACKAGE\_PROFILE\_REQUIRED”](#package_profile_required)

The package profile is missing, lacks delegated-release settings, uses a non-canonical repository URL, or names a different repository from the GitHub workflow.
Run profile setup locally with the publisher account, then start the workflow again:
*Terminal window*

```sh
pnpm exec emdash-plugin profile setup
```

This check runs before the service accepts bundle or provenance uploads.
### Public repository required <a id="public-repository-required"></a>
[Section titled “Public repository required”](#public-repository-required)

GitHub uses a private Sigstore trust root for private and internal repositories. The release verifier currently trusts only public GitHub provenance. Move the release workflow to a public repository or publish locally with `` emdash-plugin publish ``.
### `WORKLOAD_NOT_ALLOWED` <a id="workload_not_allowed"></a>
[Section titled “WORKLOAD\_NOT\_ALLOWED”](#workload_not_allowed)

The GitHub repository, owner, workflow file, ref, or environment does not match the approved workflow policy. Open the release dashboard and approve a new workflow connection with the intended scope.
### `PROFILE_FETCH_FAILED` <a id="profile_fetch_failed"></a>
[Section titled “PROFILE\_FETCH\_FAILED”](#profile_fetch_failed)

The service could not verify the profile from the publisher’s PDS. Retry after the account provider is available. Run `` emdash-plugin profile setup `` if the profile was removed or changed.
### `POLL_TIMEOUT` <a id="poll_timeout"></a>
[Section titled “POLL\_TIMEOUT”](#poll_timeout)

The Action reached `timeout-minutes` before workflow approval, release approval, or publication completed. Check the release dashboard for the intent state before rerunning. A rerun of the same GitHub Actions run reuses its idempotency key.
## Revoke automated publishing <a id="revoke-automated-publishing"></a>
[Section titled “Revoke automated publishing”](#revoke-automated-publishing)

Select **Turn off automated publishing** in the release dashboard. Revocation clears the retained release delegation. Existing package profiles, releases, moderation labels, installed plugins, and the dashboard login do not change.
Reconnect publishing and approve the workflow again before the next automated release.
## Related documentation <a id="related-documentation"></a>
[Section titled “Related documentation”](#related-documentation)

- [Bundling and publishing](/plugins/creating-plugins/publishing/) covers local publishing and bundle validation.
- [The plugin manifest](/plugins/creating-plugins/manifest/) defines package metadata and declared access.
- [Capabilities and security](/plugins/creating-plugins/capabilities/) explains the permissions reviewed during release approval and installation.
- [The plugin registry](/plugins/registry/) explains discovery, moderation, and installation verification.