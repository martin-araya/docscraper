---
title: Tooltip - Tremor
source_url: https://www.tremor.so/docs/ui/tooltip
tech: tremor
version: adhoc
scraped_at: '2026-11-30T21:39:26.637128Z'
content_hash: 2774fef400d96aa2ce004faf42166ed8320c16062911806ffa6c995d9d41fff5
breadcrumbs: []
parent: null
order: 33
license: null
source_type: file
extracted_at: '2026-11-30T21:39:26.637128+00:00'
---

UI
# Tooltip

A popup displaying element information when it’s focused or hovered.
[Radix Docs](https://www.radix-ui.com/primitives/docs/components/tooltip)
[API Reference](https://www.radix-ui.com/primitives/docs/components/tooltip#api-reference)
[GitHub](https://github.com/tremorlabs/tremor/tree/main/src/components/Tooltip)
Preview
Code
Hover over me
```tsx
import { Tooltip } from '@/components/Tooltip';  export const TooltipHero = () => (  <div className="flex justify-center">    <Tooltip content="Which KPIs are the most visited in your project">      <span className="rounded-md bg-gray-100 p-2 text-sm font-medium text-gray-700 dark:border dark:border-gray-800 dark:bg-gray-950 dark:text-gray-300">        Hover over me      </span>    </Tooltip>  </div>);
```

## [](#installation)Installation <a id="installation"></a>

1. 
1. 1

### [](#install-dependencies)Install dependencies: <a id="install-dependencies"></a>

```bash
npm install @radix-ui/react-tooltip
```
2. 
2. 2

### [](#add-component)Add component: <a id="add-component"></a>
2. Copy and paste the code into your project’s component directory. Do not forget to update the import paths.

```tsx
// Tremor Tooltip [v1.0.0]
import React from "react"import * as TooltipPrimitives from "@radix-ui/react-tooltip"
import { cx } from "@/lib/utils"
interface TooltipProps  extends Omit<TooltipPrimitives.TooltipContentProps, "content" | "onClick">,  Pick<    TooltipPrimitives.TooltipProps,    "open" | "defaultOpen" | "onOpenChange" | "delayDuration"  > {  content: React.ReactNode  onClick?: React.MouseEventHandler<HTMLButtonElement>  side?: "bottom" | "left" | "top" | "right"  showArrow?: boolean}
const Tooltip = React.forwardRef<  React.ElementRef<typeof TooltipPrimitives.Content>,  TooltipProps>(  (    {      children,      className,      content,      delayDuration,      defaultOpen,      open,      onClick,      onOpenChange,      showArrow = true,      side,      sideOffset = 10,      asChild,      ...props    }: TooltipProps,    forwardedRef,  ) => {    return (      <TooltipPrimitives.Provider delayDuration={150}>        <TooltipPrimitives.Root          open={open}          defaultOpen={defaultOpen}          onOpenChange={onOpenChange}          delayDuration={delayDuration}          tremor-id="tremor-raw"        >          <TooltipPrimitives.Trigger onClick={onClick} asChild={asChild}>            {children}          </TooltipPrimitives.Trigger>          <TooltipPrimitives.Portal>            <TooltipPrimitives.Content              ref={forwardedRef}              side={side}              sideOffset={sideOffset}              align="center"              className={cx(                // base                "max-w-60 select-none rounded-md px-2.5 py-1.5 text-sm leading-5 shadow-md",                // text color                "text-gray-50 dark:text-gray-900",                // background color                "bg-gray-900 dark:bg-gray-50",                // transition                "will-change-[transform,opacity]",                "data-[side=bottom]:animate-slide-down-and-fade data-[side=left]:animate-slide-left-and-fade data-[side=right]:animate-slide-right-and-fade data-[side=top]:animate-slide-up-and-fade data-[state=closed]:animate-hide",                className,              )}              {...props}            >              {content}              {showArrow ? (                <TooltipPrimitives.Arrow                  className="border-none fill-gray-900 dark:fill-gray-50"                  width={12}                  height={7}                  aria-hidden="true"                />              ) : null}            </TooltipPrimitives.Content>          </TooltipPrimitives.Portal>        </TooltipPrimitives.Root>      </TooltipPrimitives.Provider>    )  },)
Tooltip.displayName = "Tooltip"
export { Tooltip, type TooltipProps }
```
3. 
3. 3

### [](#update-object-object)Update globals.css <a id="update-object-object"></a>
3. Extend your theme with our animation and keyframes.

```tsx
@theme {  --animate-hide: hide 150ms cubic-bezier(0.16, 1, 0.3, 1);  --animate-slide-down-and-fade: slideDownAndFade 150ms cubic-bezier(0.16, 1, 0.3, 1);  --animate-slide-left-and-fade: slideLeftAndFade 150ms cubic-bezier(0.16, 1, 0.3, 1);  --animate-slide-up-and-fade: slideUpAndFade 150ms cubic-bezier(0.16, 1, 0.3, 1);  --animate-slide-right-and-fade: slideRightAndFade 150ms cubic-bezier(0.16, 1, 0.3, 1);
  @keyframes hide {    from {      opacity: 1;    }    to {      opacity: 0;    }  }  @keyframes slideDownAndFade {    from {      opacity: 0;      transform: translateY(-6px);    }    to {      opacity: 1;      transform: translateY(0);    }  }  @keyframes slideLeftAndFade {    from {      opacity: 0;      transform: translateX(6px);    }    to {      opacity: 1;      transform: translateX(0);    }  }  @keyframes slideUpAndFade {    from {      opacity: 0;      transform: translateY(6px);    }    to {      opacity: 1;      transform: translateY(0);    }  }  @keyframes slideRightAndFade {    from {      opacity: 0;      transform: translateX(-6px);    }    to {      opacity: 1;      transform: translateX(0);    }  }}
```

## [](#example-tooltip-sides)Example: Tooltip Sides <a id="example-tooltip-sides"></a>

There are 4 Tooltip sides. To can set a side, use the side prop.
Preview
Code
Top
Right
Bottom
Left
```tsx
import { Tooltip } from '@/components/Tooltip';  export const TooltipSideExample = () => (  <div className="flex flex-wrap justify-center gap-6">    <Tooltip side="top" content="Tooltip">      <span className="rounded-md bg-gray-100 p-2 text-sm font-medium text-gray-700 dark:border dark:border-gray-800 dark:bg-gray-950 dark:text-gray-300">        Top      </span>    </Tooltip>    <Tooltip side="right" content="Tooltip">      <span className="rounded-md bg-gray-100 p-2 text-sm font-medium text-gray-700 dark:border dark:border-gray-800 dark:bg-gray-950 dark:text-gray-300">        Right      </span>    </Tooltip>    <Tooltip side="bottom" content="Tooltip">      <span className="rounded-md bg-gray-100 p-2 text-sm font-medium text-gray-700 dark:border dark:border-gray-800 dark:bg-gray-950 dark:text-gray-300">        Bottom      </span>    </Tooltip>    <Tooltip side="left" content="Tooltip">      <span className="rounded-md bg-gray-100 p-2 text-sm font-medium text-gray-700 dark:border dark:border-gray-800 dark:bg-gray-950 dark:text-gray-300">        Left      </span>    </Tooltip>  </div>);
```

## [](#example-no-arrow)Example: No arrow <a id="example-no-arrow"></a>

To disable the arrow indicator, use the showArrow prop.
Preview
Code
Hover over me
```tsx
import { Tooltip } from '@/components/Tooltip';  export const TooltipShowArrowExample = () => (  <div className="flex justify-center">    <Tooltip      showArrow={false}      content="Which KPIs are the most visited in your project"    >      <span className="rounded-md bg-gray-100 p-2 text-sm font-medium text-gray-700 dark:border dark:border-gray-800 dark:bg-gray-950 dark:text-gray-300">        Hover over me      </span>    </Tooltip>  </div>);
```

## [](#api-reference-tooltip)API Reference: Tooltip <a id="api-reference-tooltip"></a>

This component uses the [Radix UI API](https://www.radix-ui.com/primitives/docs/components/tooltip).
Required
React.ReactNode
"bottom" | "left" | "top" | "right"
Default: "top"
boolean
Default: true
boolean
Default: false