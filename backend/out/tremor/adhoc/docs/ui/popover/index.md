---
title: Popover - Tremor
source_url: https://www.tremor.so/docs/ui/popover
tech: tremor
version: adhoc
scraped_at: '2026-11-30T21:39:20.289115Z'
content_hash: 2f560967a044242925decd37fd0ba6e11ecf032b4291b8cd18dfd71aed39cab2
breadcrumbs: []
parent: null
order: 28
license: null
source_type: file
extracted_at: '2026-11-30T21:39:20.289115+00:00'
---

UI
# Popover

Displays rich content in a portal, triggered by a button.
[Radix Docs](https://www.radix-ui.com/primitives/docs/components/popover)
[API Reference](https://www.radix-ui.com/primitives/docs/components/popover#api-reference)
[GitHub](https://github.com/tremorlabs/tremor/tree/main/src/components/Popover)
Preview
Code
```tsx
import { Button } from "@/components/Button"import { Popover, PopoverContent, PopoverTrigger } from "@/components/Popover"
export const PopoverHero = () => (  <div className="flex justify-center">    <Popover>      <PopoverTrigger asChild>        <Button variant="primary">Open</Button>      </PopoverTrigger>      <PopoverContent className="p-4">        <div className="flex flex-col gap-4">          <div className="space-y-1">            <p className="text-sm font-medium text-gray-700 dark:text-gray-300">Billed to:</p>            <p className="text-gray-800 dark:text-gray-200">ForDailyUseCo Ltd.</p>          </div>          <div className="space-y-1">            <div className="flex items-center">              <p className="text-sm font-medium text-gray-700 dark:text-gray-300">Spent by:</p>            </div>            <p className="text-gray-800 dark:text-gray-200">ForDailyUseCo Ltd.</p>          </div>        </div>      </PopoverContent>    </Popover>  </div>);
```

## [](#installation)Installation <a id="installation"></a>

1. 
1. 1

### [](#install-dependencies)Install dependencies: <a id="install-dependencies"></a>

```bash
npm install @radix-ui/react-popover
```
2. 
2. 2

### [](#add-component)Add component: <a id="add-component"></a>
2. Copy and paste the code into your project’s component directory. Do not forget to update the import paths.

```tsx
// Tremor Popover [v0.0.3]
import React from "react"import * as PopoverPrimitives from "@radix-ui/react-popover"
import { cx } from "@/lib/utils"
const Popover = (  props: React.ComponentPropsWithoutRef<typeof PopoverPrimitives.Root>,) => {  return <PopoverPrimitives.Root {...props} />}
Popover.displayName = "Popover"
const PopoverTrigger = React.forwardRef<  React.ElementRef<typeof PopoverPrimitives.Trigger>,  React.ComponentPropsWithoutRef<typeof PopoverPrimitives.Trigger>>((props, forwardedRef) => {  return <PopoverPrimitives.Trigger ref={forwardedRef} {...props} />})
PopoverTrigger.displayName = "PopoverTrigger"
const PopoverAnchor = React.forwardRef<  React.ElementRef<typeof PopoverPrimitives.Anchor>,  React.ComponentPropsWithoutRef<typeof PopoverPrimitives.Anchor>>((props, forwardedRef) => {  return <PopoverPrimitives.Anchor ref={forwardedRef} {...props} />})
PopoverAnchor.displayName = "PopoverAnchor"
const PopoverClose = React.forwardRef<  React.ElementRef<typeof PopoverPrimitives.Close>,  React.ComponentPropsWithoutRef<typeof PopoverPrimitives.Close>>((props, forwardedRef) => {  return <PopoverPrimitives.Close ref={forwardedRef} {...props} />})
PopoverClose.displayName = "PopoverClose"
type ContentProps = React.ComponentPropsWithoutRef<  typeof PopoverPrimitives.Content>
const PopoverContent = React.forwardRef<  React.ElementRef<typeof PopoverPrimitives.Content>,  ContentProps>(  (    {      className,      sideOffset = 10,      side = "bottom",      align = "center",      collisionPadding,      avoidCollisions = true,      ...props    }: ContentProps,    forwardedRef,  ) => {    return (      <PopoverPrimitives.Portal>        <PopoverPrimitives.Content          ref={forwardedRef}          sideOffset={sideOffset}          side={side}          align={align}          collisionPadding={collisionPadding}          avoidCollisions={avoidCollisions}          className={cx(            // base            "max-h-[var(--radix-popper-available-height)] min-w-60 overflow-hidden rounded-md border p-2.5 text-sm shadow-md",            // border color            "border-gray-200 dark:border-gray-800",            // text color            "text-gray-900 dark:text-gray-50",            // background color            "bg-white dark:bg-gray-950",            // transition            "will-change-[transform,opacity]",            "data-[state=closed]:animate-hide",            "data-[state=open]:data-[side=bottom]:animate-slide-down-and-fade data-[state=open]:data-[side=left]:animate-slide-left-and-fade data-[state=open]:data-[side=right]:animate-slide-right-and-fade data-[state=open]:data-[side=top]:animate-slide-up-and-fade",
            className,          )}          tremor-id="tremor-raw"          // https://github.com/radix-ui/primitives/issues/1159          onWheel={(event) => {            event.stopPropagation()            const isScrollingDown = event.deltaY > 0            if (isScrollingDown) {              event.currentTarget.dispatchEvent(                new KeyboardEvent("keydown", { key: "ArrowDown" }),              )            } else {              event.currentTarget.dispatchEvent(                new KeyboardEvent("keydown", { key: "ArrowUp" }),              )            }          }}          {...props}        />      </PopoverPrimitives.Portal>    )  },)PopoverContent.displayName = "PopoverContent"
export { Popover, PopoverAnchor, PopoverClose, PopoverContent, PopoverTrigger }
```
3. 
3. 3

### [](#update-object-object)Update globals.css <a id="update-object-object"></a>

```tsx
@theme {  --animate-hide: hide 150ms cubic-bezier(0.16, 1, 0.3, 1);  --animate-slide-down-and-fade: slideDownAndFade 150ms cubic-bezier(0.16, 1, 0.3, 1);  --animate-slide-left-and-fade: slideLeftAndFade 150ms cubic-bezier(0.16, 1, 0.3, 1);  --animate-slide-up-and-fade: slideUpAndFade 150ms cubic-bezier(0.16, 1, 0.3, 1);  --animate-slide-right-and-fade: slideRightAndFade 150ms cubic-bezier(0.16, 1, 0.3, 1);
  @keyframes hide {    from {      opacity: 1;    }    to {      opacity: 0;    }  }  @keyframes slideDownAndFade {    from {      opacity: 0;      transform: translateY(-6px);    }    to {      opacity: 1;      transform: translateY(0);    }  }  @keyframes slideLeftAndFade {    from {      opacity: 0;      transform: translateX(6px);    }    to {      opacity: 1;      transform: translateX(0);    }  }  @keyframes slideUpAndFade {    from {      opacity: 0;      transform: translateY(6px);    }    to {      opacity: 1;      transform: translateY(0);    }  }  @keyframes slideRightAndFade {    from {      opacity: 0;      transform: translateX(-6px);    }    to {      opacity: 1;      transform: translateX(0);    }  }}
```

## [](#example)Example <a id="example"></a>
Preview
Code

```tsx
import { Button } from "@/components/Button"import { Popover, PopoverContent, PopoverTrigger } from "@/components/Popover"
export const PopoverExample = () => (  <div className="flex justify-center">    <Popover>      <PopoverTrigger asChild>        <Button variant="primary">Open</Button>      </PopoverTrigger>      <PopoverContent className="p-4">        <div className="flex flex-col gap-4">          <div className="space-y-1">            <p className="text-sm font-medium text-gray-700 dark:text-gray-300">Billed to:</p>            <p className="text-gray-800 dark:text-gray-200">ForDailyUseCo Ltd.</p>          </div>          <div className="space-y-1">            <div className="flex items-center">              <p className="text-sm font-medium text-gray-700 dark:text-gray-300">Spent by:</p>            </div>            <p className="text-gray-800 dark:text-gray-200">ForDailyUseCo Ltd.</p>          </div>        </div>      </PopoverContent>    </Popover>  </div>);
```

## [](#api-reference-popover)API Reference: Popover <a id="api-reference-popover"></a>

This component uses the [Radix UI API](https://www.radix-ui.com/primitives/docs/components/popover#root).
## [](#api-reference-popoveranchor)API Reference: PopoverAnchor <a id="api-reference-popoveranchor"></a>

This component uses the [Radix UI API](https://www.radix-ui.com/primitives/docs/components/popover#anchor).
## [](#api-reference-popoverclose)API Reference: PopoverClose <a id="api-reference-popoverclose"></a>

This component uses the [Radix UI API](https://www.radix-ui.com/primitives/docs/components/popover#close).
## [](#api-reference-popovercontent)API Reference: PopoverContent <a id="api-reference-popovercontent"></a>

This component uses the [Radix UI API](https://www.radix-ui.com/primitives/docs/components/popover#content).
"center" | "start" | "end"
Default: "center"
"bottom" | "left" | "top" | "right"
Default: "bottom"
number
Default: 10
## [](#api-reference-popovertrigger)API Reference: PopoverTrigger <a id="api-reference-popovertrigger"></a>

This component uses the [Radix UI API](https://www.radix-ui.com/primitives/docs/components/popover#trigger).