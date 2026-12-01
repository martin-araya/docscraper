---
title: Badge - Tremor
source_url: https://www.tremor.so/docs/ui/badge
tech: tremor
version: adhoc
scraped_at: '2026-11-30T21:39:22.610685Z'
content_hash: 3e3c95b3be2fe472a5a5d9928f1bcfd0ec42fdd55f24231d852eab7c1889026d
breadcrumbs: []
parent: null
order: 21
license: null
source_type: file
extracted_at: '2026-11-30T21:39:22.610685+00:00'
---

UI
# Badge

Badges highlight information.
[GitHub](https://github.com/tremorlabs/tremor/tree/main/src/components/Badge)
Preview
Code
Default
Neutral
Success
Warning
Error
```tsx
import { Badge } from '@/components/Badge';    export const BadgeHero = () => (  <div className="flex flex-wrap justify-center gap-3">    <Badge>Default</Badge>    <Badge variant="neutral">Neutral</Badge>    <Badge variant="success">Success</Badge>    <Badge variant="warning">Warning</Badge>    <Badge variant="error">Error</Badge>  </div>);
```

## [](#installation)Installation <a id="installation"></a>

1. 
1. 1

### [](#install-dependencies)Install dependencies: <a id="install-dependencies"></a>

```bash
npm install tailwind-variants
```
2. 
2. 2

### [](#add-component)Add component: <a id="add-component"></a>
2. Copy and paste the code into your project’s component directory. Do not forget to update the import paths.

```tsx
// Tremor Badge [v1.0.0]
import React from "react"import { tv, type VariantProps } from "tailwind-variants"
import { cx } from "@/lib/utils"
const badgeVariants = tv({  base: cx(    "inline-flex items-center gap-x-1 whitespace-nowrap rounded-md px-2 py-1 text-xs font-medium ring-1 ring-inset",  ),  variants: {    variant: {      default: [        "bg-blue-50 text-blue-900 ring-blue-500/30",        "dark:bg-blue-400/10 dark:text-blue-400 dark:ring-blue-400/30",      ],      neutral: [        "bg-gray-50 text-gray-900 ring-gray-500/30",        "dark:bg-gray-400/10 dark:text-gray-400 dark:ring-gray-400/20",      ],      success: [        "bg-emerald-50 text-emerald-900 ring-emerald-600/30",        "dark:bg-emerald-400/10 dark:text-emerald-400 dark:ring-emerald-400/20",      ],      error: [        "bg-red-50 text-red-900 ring-red-600/20",        "dark:bg-red-400/10 dark:text-red-400 dark:ring-red-400/20",      ],      warning: [        "bg-yellow-50 text-yellow-900 ring-yellow-600/30",        "dark:bg-yellow-400/10 dark:text-yellow-500 dark:ring-yellow-400/20",      ],    },  },  defaultVariants: {    variant: "default",  },})
interface BadgeProps  extends React.ComponentPropsWithoutRef<"span">,  VariantProps<typeof badgeVariants> { }
const Badge = React.forwardRef<HTMLSpanElement, BadgeProps>(  ({ className, variant, ...props }: BadgeProps, forwardedRef) => {    return (      <span        ref={forwardedRef}        className={cx(badgeVariants({ variant }), className)}        tremor-id="tremor-raw"        {...props}      />    )  },)
Badge.displayName = "Badge"
export { Badge, badgeVariants, type BadgeProps }
```

## [](#example-customized-badge)Example: Customized badge <a id="example-customized-badge"></a>

To customise the badge, use the className attribute.
Preview
Code
Export Request
Your export is ready for download: 263 transactions
```tsx
import { Badge } from '@/components/Badge';
export const BadgeExample = () => (  <div className="flex items-center justify-between gap-8 rounded-md bg-blue-50 py-2.5 pl-2.5 pr-4 text-sm dark:bg-blue-900/50">    <div className="flex items-center gap-2 truncate">      <Badge className="ring-none dark:ring-none rounded-full bg-blue-800 text-white dark:bg-blue-500 dark:text-white">        Export Request      </Badge>      <span className="truncate text-blue-800 dark:text-blue-400">        Your export is ready for download:{" "}        <span className="font-semibold">263 transactions</span>      </span>    </div>    <button className="font-semibold text-blue-800 dark:text-blue-400">      Download    </button>  </div>);
```

## [](#example-anchor-with-badgevariants-style)Example: Anchor with badgeVariants style <a id="example-anchor-with-badgevariants-style"></a>

We can use the created badge styles to style any other component like the badges. Here we apply the badgeVariants to an anchor element.
Preview
Code
Anchor element
```tsx
import { badgeVariants } from "@/components/Badge"import { cx } from "@/lib/utils"
export const BadgeAnchorWithBageStylesExample = () => (  <div className="flex justify-center">    <a className={cx(badgeVariants({ variant: "success" }), "cursor-pointer")}>      Anchor element    </a>  </div>)
```

## [](#api-reference-badge)API Reference: Badge <a id="api-reference-badge"></a>

This component is based on the span element and supports all of its props.
"default" | "neutral" | "success" | "error" | "warning"
Default: "default"