---
title: Dialog - Tremor
source_url: https://www.tremor.so/docs/ui/dialog
tech: tremor
version: adhoc
scraped_at: '2026-11-30T21:39:28.681029Z'
content_hash: 8cbf1d9f54661272ac842c8ba7b473f55b7b625d8d0236f8b2e09207c89da725
breadcrumbs: []
parent: null
order: 25
license: null
source_type: file
extracted_at: '2026-11-30T21:39:28.681029+00:00'
---

UI
# Dialog

A window displayed over the primary window, rendering the content beneath inactive.
[Radix Docs](https://www.radix-ui.com/primitives/docs/components/dialog)
[API Reference](https://www.radix-ui.com/primitives/docs/components/dialog#api-reference)
[GitHub](https://github.com/tremorlabs/tremor/tree/main/src/components/Dialog)
Preview
Code
```tsx
import { Button } from '@/components/Button';import {  Dialog,  DialogClose,  DialogContent,  DialogDescription,  DialogFooter,  DialogHeader,  DialogTitle,  DialogTrigger,} from "@/components/Dialog";
export const DialogHero = () => (  <div className="flex justify-center">    <Dialog>      <DialogTrigger asChild>        <Button variant="secondary">Open Dialog</Button>      </DialogTrigger>      <DialogContent className="sm:max-w-lg">        <DialogHeader>          <DialogTitle>Account Created Successfully</DialogTitle>          <DialogDescription className="mt-1 text-sm leading-6">            Your account has been created successfully. You can now login to            your account. For more information, please contact us.          </DialogDescription>        </DialogHeader>        <DialogFooter className="mt-6">          <DialogClose asChild>            <Button              className="mt-2 w-full sm:mt-0 sm:w-fit"              variant="secondary"            >              Go back            </Button>          </DialogClose>          <DialogClose asChild>            <Button className="w-full sm:w-fit">Ok, got it!</Button>          </DialogClose>        </DialogFooter>      </DialogContent>    </Dialog>  </div>);
```

## [](#installation)Installation <a id="installation"></a>

1. 
1. 1

### [](#install-dependencies)Install dependencies: <a id="install-dependencies"></a>

```bash
npm install @radix-ui/react-dialog
```
2. 
2. 2

### [](#add-component)Add component: <a id="add-component"></a>
2. Copy and paste the code into your project’s component directory. Do not forget to update the import paths.

```tsx
// Tremor Dialog [v1.0.0]
import React from "react"import * as DialogPrimitives from "@radix-ui/react-dialog"
import { cx, focusRing } from "@/lib/utils"
const Dialog = (  props: React.ComponentPropsWithoutRef<typeof DialogPrimitives.Root>,) => {  return <DialogPrimitives.Root {...props} />}Dialog.displayName = "Dialog"
const DialogTrigger = DialogPrimitives.Trigger
DialogTrigger.displayName = "DialogTrigger"
const DialogClose = DialogPrimitives.Close
DialogClose.displayName = "DialogClose"
const DialogPortal = DialogPrimitives.Portal
DialogPortal.displayName = "DialogPortal"
const DialogOverlay = React.forwardRef<  React.ElementRef<typeof DialogPrimitives.Overlay>,  React.ComponentPropsWithoutRef<typeof DialogPrimitives.Overlay>>(({ className, ...props }, forwardedRef) => {  return (    <DialogPrimitives.Overlay      ref={forwardedRef}      className={cx(        // base        "fixed inset-0 z-50 overflow-y-auto",        // background color        "bg-black/70",        // transition        "data-[state=open]:animate-dialog-overlay-show",        className,      )}      {...props}    />  )})
DialogOverlay.displayName = "DialogOverlay"
const DialogContent = React.forwardRef<  React.ElementRef<typeof DialogPrimitives.Content>,  React.ComponentPropsWithoutRef<typeof DialogPrimitives.Content>>(({ className, ...props }, forwardedRef) => {  return (    <DialogPortal>      <DialogOverlay>        <DialogPrimitives.Content          ref={forwardedRef}          className={cx(            // base            "fixed left-1/2 top-1/2 z-50 w-[95vw] max-w-lg -translate-x-1/2 -translate-y-1/2 overflow-y-auto rounded-md border p-6 shadow-lg",            // border color            "border-gray-200 dark:border-gray-900",            // background color            "bg-white dark:bg-[#090E1A]",            // transition            "data-[state=open]:animate-dialog-content-show",            focusRing,            className,          )}          tremor-id="tremor-raw"          {...props}        />      </DialogOverlay>    </DialogPortal>  )})
DialogContent.displayName = "DialogContent"
const DialogHeader = ({  className,  ...props}: React.HTMLAttributes<HTMLDivElement>) => {  return <div className={cx("flex flex-col gap-y-1", className)} {...props} />}
DialogHeader.displayName = "DialogHeader"
const DialogTitle = React.forwardRef<  React.ElementRef<typeof DialogPrimitives.Title>,  React.ComponentPropsWithoutRef<typeof DialogPrimitives.Title>>(({ className, ...props }, forwardedRef) => (  <DialogPrimitives.Title    ref={forwardedRef}    className={cx(      // base      "text-lg font-semibold",      // text color      "text-gray-900 dark:text-gray-50",      className,    )}    {...props}  />))
DialogTitle.displayName = "DialogTitle"
const DialogDescription = React.forwardRef<  React.ElementRef<typeof DialogPrimitives.Description>,  React.ComponentPropsWithoutRef<typeof DialogPrimitives.Description>>(({ className, ...props }, forwardedRef) => {  return (    <DialogPrimitives.Description      ref={forwardedRef}      className={cx("text-gray-500 dark:text-gray-500", className)}      {...props}    />  )})
DialogDescription.displayName = "DialogDescription"
const DialogFooter = ({  className,  ...props}: React.HTMLAttributes<HTMLDivElement>) => {  return (    <div      className={cx(        "flex flex-col-reverse sm:flex-row sm:justify-end sm:space-x-2",        className,      )}      {...props}    />  )}
DialogFooter.displayName = "DialogFooter"
export {  Dialog,  DialogClose,  DialogContent,  DialogDescription,  DialogFooter,  DialogHeader,  DialogTitle,  DialogTrigger,}
```
3. 
3. 3

### [](#update-object-object)Update globals.css <a id="update-object-object"></a>

```tsx
@theme {  --animate-dialog-overlay-show: dialogOverlayShow 150ms cubic-bezier(0.16, 1, 0.3, 1);  --animate-dialog-content-show: dialogContentShow 150ms cubic-bezier(0.16, 1, 0.3, 1);
  @keyframes dialogOverlayShow {    from {      opacity: 0;    }    to {      opacity: 1;    }  }  @keyframes dialogContentShow {    from {      opacity: 0;      transform: translate(-50%, -45%) scale(0.95);    }    to {      opacity: 1;      transform: translate(-50%, -50%) scale(1);    }  }}
```

## [](#example)Example <a id="example"></a>
Preview
Code

```tsx
import { Button } from '@/components/Button';import {  Dialog,  DialogClose,  DialogContent,  DialogDescription,  DialogFooter,  DialogHeader,  DialogTitle,  DialogTrigger,} from "@/components/Dialog";
export const DialogExample = () => (  <>    <div className="flex justify-center">      <Dialog>        <DialogTrigger asChild>          <Button variant="secondary">Open Dialog</Button>        </DialogTrigger>        <DialogContent className="sm:max-w-lg">          <DialogHeader>            <DialogTitle>Account Created Successfully</DialogTitle>            <DialogDescription className="mt-1 text-sm leading-6">              Your account has been created successfully. You can now login to              your account. For more information, please contact us.            </DialogDescription>          </DialogHeader>          <DialogFooter className="mt-6">            <DialogClose asChild>              <Button                className="mt-2 w-full sm:mt-0 sm:w-fit"                variant="secondary"              >                Go back              </Button>            </DialogClose>            <DialogClose asChild>              <Button className="w-full sm:w-fit">Ok, got it!</Button>            </DialogClose>          </DialogFooter>        </DialogContent>      </Dialog>    </div>  </>);
```

## [](#api-reference-dialog)API Reference: Dialog <a id="api-reference-dialog"></a>

This component uses the [Radix UI API](https://www.radix-ui.com/primitives/docs/components/dialog#root).
## [](#api-reference-dialogtrigger)API Reference: DialogTrigger <a id="api-reference-dialogtrigger"></a>

This component uses the [Radix UI API](https://www.radix-ui.com/primitives/docs/components/dialog#trigger).
## [](#api-reference-dialogtitle)API Reference: DialogTitle <a id="api-reference-dialogtitle"></a>

This component uses the [Radix UI API](https://www.radix-ui.com/primitives/docs/components/dialog#title).
## [](#api-reference-dialogdescription)API Reference: DialogDescription <a id="api-reference-dialogdescription"></a>

This component uses the [Radix UI API](https://www.radix-ui.com/primitives/docs/components/dialog#Description).
## [](#api-reference-dialogheader)API Reference: DialogHeader <a id="api-reference-dialogheader"></a>

This component is based on the div element and supports all of its props.
## [](#api-reference-dialogclose)API Reference: DialogClose <a id="api-reference-dialogclose"></a>

This component uses the [Radix UI API](https://www.radix-ui.com/primitives/docs/components/dialog#close).
## [](#api-reference-dialogcontent)API Reference: DialogContent <a id="api-reference-dialogcontent"></a>

This component uses the [Radix UI API](https://www.radix-ui.com/primitives/docs/components/dialog#content).
## [](#api-reference-dialogfooter)API Reference: DialogFooter <a id="api-reference-dialogfooter"></a>

This component is based on the div element and supports all of its props.