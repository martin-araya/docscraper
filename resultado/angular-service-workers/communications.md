---
title: Communicating with the Service Worker
source_url: https://angular.dev/ecosystem/service-workers/communications
tech: angular
version: adhoc
scraped_at: '2026-11-23T20:42:37.640817Z'
content_hash: 31dece7170ba50414ce984df528d3e3f18877224ce13b3dc8a625e6ca8748e4c
breadcrumbs: []
parent: null
order: 0
license: null
---

Extended Ecosystem
Service Workers & PWAs

# Communicating with the Service Worker

Enabling service worker support does more than just register the service worker; it also provides services you can use to interact with the service worker and control the caching of your application.
## [`SwUpdate` service](#swupdate-service) <a id="swupdate-service"></a>

The [`SwUpdate`](/api/service-worker/SwUpdate) service gives you access to events that indicate when the service worker discovers and installs an available update for your application.
The [`SwUpdate`](/api/service-worker/SwUpdate) service supports three separate operations:
- Receiving notifications when an updated version is *detected* on the server, *installed and ready* to be used locally or when an *installation fails*.
- Asking the service worker to check the server for new updates.
- Asking the service worker to activate the latest version of the application for the current tab.

### [Version updates](#version-updates) <a id="version-updates"></a>

The `versionUpdates` is an `Observable` property of [`SwUpdate`](/api/service-worker/SwUpdate) and emits four event types:
```mermaid
block-beta
columns 2
  h_0["<b>Event types</b>"]
  h_1["<b>Details</b>"]
  c_0_0["`VersionDetectedEvent`"]
  c_0_1["Emitted when the service worker has detected a new version of the app on the server and is about to start downloading..."]
  c_1_0["`NoNewVersionDetectedEvent`"]
  c_1_1["Emitted when the service worker has checked the version of the app on the server and did not find a new version."]
  c_2_0["`VersionReadyEvent`"]
  c_2_1["Emitted when a new version of the app is available to be activated by clients. It may be used to notify the user of a..."]
  c_3_0["`VersionInstallationFailedEvent`"]
  c_3_1["Emitted when the installation of a new version failed. It may be used for logging/monitoring purposes."]
```

| Event types | Details |
|---|---|
| [`VersionDetectedEvent`](/api/service-worker/VersionDetectedEvent) | Emitted when the service worker has detected a new version of the app on the server and is about to start downloading it. |
| [`NoNewVersionDetectedEvent`](/api/service-worker/NoNewVersionDetectedEvent) | Emitted when the service worker has checked the version of the app on the server and did not find a new version. |
| [`VersionReadyEvent`](/api/service-worker/VersionReadyEvent) | Emitted when a new version of the app is available to be activated by clients. It may be used to notify the user of an available update or prompt them to refresh the page. |
| [`VersionInstallationFailedEvent`](/api/service-worker/VersionInstallationFailedEvent) | Emitted when the installation of a new version failed. It may be used for logging/monitoring purposes. |


### log-update.service.ts

```text
@Service()
export class LogUpdateService {
  private updates = inject(SwUpdate);
  constructor() {
    this.updates.versionUpdates.subscribe((evt) => {
      switch (evt.type) {
        case 'VERSION_DETECTED':
          console.log(`Downloading new app version: ${evt.version.hash}`);
          break;
        case 'VERSION_READY':
          console.log(`Current app version: ${evt.currentVersion.hash}`);
          console.log(`New app version ready for use: ${evt.latestVersion.hash}`);
          break;
        case 'VERSION_INSTALLATION_FAILED':
          console.log(`Failed to install app version '${evt.version.hash}': ${evt.error}`);
          break;
      }
    });
  }
}
```

### [Checking for updates](#checking-for-updates) <a id="checking-for-updates"></a>

It's possible to ask the service worker to check if any updates have been deployed to the server.
The service worker checks for updates during initialization and on each navigation request —that is, when the user navigates from a different address to your application.
However, you might choose to manually check for updates if you have a site that changes frequently or want updates to happen on a schedule.
Do this with the `checkForUpdate()` method:
### check-for-update.service.ts

```text
import {ApplicationRef, inject, Service} from '@angular/core';
import {SwUpdate} from '@angular/service-worker';
import {concat, interval, first} from 'rxjs';

@Service()
export class CheckForUpdateService {
  private appRef = inject(ApplicationRef);
  private updates = inject(SwUpdate);

  constructor() {
    // Allow the app to stabilize first, before starting
    // polling for updates with `interval()`.
    const appIsStable$ = this.appRef.isStable.pipe(first((isStable) => isStable === true));
    const everySixHours$ = interval(6 * 60 * 60 * 1000);
    const everySixHoursOnceAppIsStable$ = concat(appIsStable$, everySixHours$);

    everySixHoursOnceAppIsStable$.subscribe(async () => {
      try {
        const updateFound = await this.updates.checkForUpdate();
        console.log(updateFound ? 'A new version is available.' : 'Already on the latest version.');
      } catch (err) {
        console.error('Failed to check for updates:', err);
      }
    });
  }
}
```

This method returns a `Promise<boolean>` which indicates if an update is available for activation.
The check might fail, which will cause a rejection of the `Promise`.
### Stabilization and service worker registration

In order to avoid negatively affecting the initial rendering of the page, by default the Angular service worker service waits for up to 30 seconds for the application to stabilize before registering the ServiceWorker script.
Constantly polling for updates, for example, with [setInterval()](https://developer.mozilla.org/docs/Web/API/WindowOrWorkerGlobalScope/setInterval) or RxJS' [interval()](https://rxjs.dev/api/index/function/interval), prevents the application from stabilizing and the ServiceWorker script is not registered with the browser until the 30 seconds upper limit is reached.
This is true for any kind of polling done by your application.
Check the [isStable](api/core/ApplicationRef#isStable) documentation for more information.
Avoid that delay by waiting for the application to stabilize first, before starting to poll for updates, as shown in the preceding example.
Alternatively, you might want to define a different [registration strategy](api/service-worker/SwRegistrationOptions#registrationStrategy) for the ServiceWorker.
### [Updating to the latest version](#updating-to-the-latest-version) <a id="updating-to-the-latest-version"></a>

You can update an existing tab to the latest version by reloading the page as soon as a new version is ready.
To avoid disrupting the user's progress, it is generally a good idea to prompt the user and let them confirm that it is OK to reload the page and update to the latest version:
### prompt-update.service.ts

```text
@Service()
export class PromptUpdateService {
  constructor() {
    const swUpdate = inject(SwUpdate);
    swUpdate.versionUpdates
      .pipe(filter((evt): evt is VersionReadyEvent => evt.type === 'VERSION_READY'))
      .subscribe((evt) => {
        if (promptUser(evt)) {
          // Reload the page to update to the latest version.
          document.location.reload();
        }
      });
  }
}
```

### Safety of updating without reloading

Calling `activateUpdate()` updates a tab to the latest version without reloading the page, but this could break the application.
Updating without reloading can create a version mismatch between the application shell and other page resources, such as lazy-loaded chunks, whose filenames may change between versions.
You should only use `activateUpdate()`, if you are certain it is safe for your specific use case.
### [Handling an unrecoverable state](#handling-an-unrecoverable-state) <a id="handling-an-unrecoverable-state"></a>

In some cases, the version of the application used by the service worker to serve a client might be in a broken state that cannot be recovered from without a full page reload.
For example, imagine the following scenario:
1. A user opens the application for the first time and the service worker caches the latest version of the application.
Assume the application's cached assets include `index.html`, `main.<main-hash-1>.js` and `lazy-chunk.<lazy-hash-1>.js`.
2. The user closes the application and does not open it for a while.
3. After some time, a new version of the application is deployed to the server.
This newer version includes the files `index.html`, `main.<main-hash-2>.js` and `lazy-chunk.<lazy-hash-2>.js`.

**IMPORTANT:** The hashes are different now, because the content of the files changed. The old version is no longer available on the server.
1. In the meantime, the user's browser decides to evict `lazy-chunk.<lazy-hash-1>.js` from its cache.
Browsers might decide to evict specific (or all) resources from a cache in order to reclaim disk space.
2. The user opens the application again.
The service worker serves the latest version known to it at this point, namely the old version (`index.html` and `main.<main-hash-1>.js`).
3. At some later point, the application requests the lazy bundle, `lazy-chunk.<lazy-hash-1>.js`.
4. The service worker is unable to find the asset in the cache (remember that the browser evicted it).
Nor is it able to retrieve it from the server (because the server now only has `lazy-chunk.<lazy-hash-2>.js` from the newer version).

In the preceding scenario, the service worker is not able to serve an asset that would normally be cached.
That particular application version is broken and there is no way to fix the state of the client without reloading the page.
In such cases, the service worker notifies the client by sending an [`UnrecoverableStateEvent`](/api/service-worker/UnrecoverableStateEvent) event.
Subscribe to [`SwUpdate#unrecoverable`](/api/service-worker/SwUpdate#unrecoverable) to be notified and handle these errors.
### handle-unrecoverable-state.service.ts

```text
@Service()
export class HandleUnrecoverableStateService {
  private updates = inject(SwUpdate);
  constructor() {
    this.updates.unrecoverable.subscribe((event) => {
      notifyUser(
        'An error occurred that we cannot recover from:\n' +
          event.reason +
          '\n\nPlease reload the page.',
      );
    });
  }
}
```

## [More on Angular service workers](#more-on-angular-service-workers) <a id="more-on-angular-service-workers"></a>

You might also be interested in the following: