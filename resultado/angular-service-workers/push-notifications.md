---
title: Push notifications
source_url: https://angular.dev/ecosystem/service-workers/push-notifications
tech: angular
version: adhoc
scraped_at: '2026-11-23T20:42:37.641383Z'
content_hash: b15450a250d3d31416e5e8f891e5d01a0ad86e577a691f17859e36e6ec2984b2
breadcrumbs: []
parent: null
order: 0
license: null
---

Extended Ecosystem
Service Workers & PWAs

# Push notifications

Push notifications are a compelling way to engage users.
Through the power of service workers, notifications can be delivered to a device even when your application is not in focus.
The Angular service worker enables the display of push notifications and the handling of notification click events.
**HELPFUL:** When using the Angular service worker, push notification interactions are handled using the [`SwPush`](/api/service-worker/SwPush) service.
To learn more about the browser APIs involved see [Push API](https://developer.mozilla.org/docs/Web/API/Push_API) and [Using the Notifications API](https://developer.mozilla.org/docs/Web/API/Notifications_API/Using_the_Notifications_API).
## [Notification payload](#notification-payload) <a id="notification-payload"></a>

Invoke push notifications by pushing a message with a valid payload.
See [`SwPush`](/api/service-worker/SwPush) for guidance.
**HELPFUL:** In Chrome, you can test push notifications without a backend.
Open Devtools -\> Application -\> Service Workers and use the `Push` input to send a JSON notification payload.
## [Notification click handling](#notification-click-handling) <a id="notification-click-handling"></a>

The default behavior for the `notificationclick` event is to close the notification and notify [`SwPush.notificationClicks`](/api/service-worker/SwPush#notificationClicks).
You can specify an additional operation to be executed on `notificationclick` by adding an `onActionClick` property to the `data` object, and providing a `default` entry.
This is especially useful for when there are no open clients when a notification is clicked.
```text
{
  "notification": {
    "title": "New Notification!",
    "data": {
      "onActionClick": {
        "default": {"operation": "openWindow", "url": "foo"}
      }
    }
  }
}
```

### [Operations](#operations) <a id="operations"></a>

The Angular service worker supports the following operations:
```mermaid
block-beta
columns 2
  h_0["<b>Operations</b>"]
  h_1["<b>Details</b>"]
  c_0_0["`openWindow`"]
  c_0_1["Opens a new tab at the specified URL."]
  c_1_0["`focusLastFocusedOrOpen`"]
  c_1_1["Focuses the last focused client. If there is no client open, then it opens a new tab at the specified URL."]
  c_2_0["`navigateLastFocusedOrOpen`"]
  c_2_1["Focuses the last focused client and navigates it to the specified URL. If there is no client open, then it opens a ne..."]
  c_3_0["`sendRequest`"]
  c_3_1["Send a simple GET request to the specified URL."]
```

| Operations | Details |
|---|---|
| `openWindow` | Opens a new tab at the specified URL. |
| `focusLastFocusedOrOpen` | Focuses the last focused client. If there is no client open, then it opens a new tab at the specified URL. |
| `navigateLastFocusedOrOpen` | Focuses the last focused client and navigates it to the specified URL. If there is no client open, then it opens a new tab at the specified URL. |
| `sendRequest` | Send a simple GET request to the specified URL. |


**IMPORTANT:** URLs are resolved relative to the service worker's registration scope.  
If an `onActionClick` item does not define a `url`, then the service worker's registration scope is used.
### [Actions](#actions) <a id="actions"></a>

Actions offer a way to customize how the user can interact with a notification.
Using the `actions` property, you can define a set of available actions.
Each action is represented as an action button that the user can click to interact with the notification.
In addition, using the `onActionClick` property on the `data` object, you can tie each action to an operation to be performed when the corresponding action button is clicked:
```text
{
  "notification": {
    "title": "New Notification!",
    "actions": [
      {"action": "foo", "title": "Open new tab"},
      {"action": "bar", "title": "Focus last"},
      {"action": "baz", "title": "Navigate last"},
      {"action": "qux", "title": "Send request in the background"},
      {"action": "other", "title": "Just notify existing clients"}
    ],
    "data": {
      "onActionClick": {
        "default": {"operation": "openWindow"},
        "foo": {"operation": "openWindow", "url": "/absolute/path"},
        "bar": {"operation": "focusLastFocusedOrOpen", "url": "relative/path"},
        "baz": {"operation": "navigateLastFocusedOrOpen", "url": "https://other.domain.com/"},
        "qux": {"operation": "sendRequest", "url": "https://yet.another.domain.com/"}
      }
    }
  }
}
```

**IMPORTANT:** If an action does not have a corresponding `onActionClick` entry, then the notification is closed and [`SwPush.notificationClicks`](/api/service-worker/SwPush#notificationClicks) is notified on existing clients.
## [More on Angular service workers](#more-on-angular-service-workers) <a id="more-on-angular-service-workers"></a>

You might also be interested in the following: