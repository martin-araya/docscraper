---
title: Progress Circle - Tremor
source_url: https://www.tremor.so/docs/visualizations/progress-circle
tech: tremor
version: adhoc
scraped_at: '2026-11-30T21:39:24.164865Z'
content_hash: 57ba19e3e8bf466d91873d5bcbbe2491f285314187d4389226a4156cfcf9eb19
breadcrumbs: []
parent: null
order: 46
license: null
source_type: file
extracted_at: '2026-11-30T21:39:24.164865+00:00'
---

Visualizations
# Progress Circle

Visual element to indicate progress, performance, or status represented in a circular shape.
[GitHub](https://github.com/tremorlabs/tremor/tree/main/src/components/ProgressCircle)
Preview
Code
```tsx
import { ProgressCircle } from '@/components/ProgressCircle'
export const ProgressCircleHero = () => (  <ProgressCircle value={62} className="mx-auto" />)
```

## [](#installation)Installation <a id="installation"></a>

1. 
1. 1

### [](#install-dependencies)Install dependencies: <a id="install-dependencies"></a>

```bash
npm i tailwind-variants
```
2. 
2. 2

### [](#add-component)Add component: <a id="add-component"></a>
2. Copy and paste the code into your project’s component directory. Do not forget to update the import paths.

```tsx
// Tremor ProgressCircle [v0.0.3]
import React from "react"import { tv, VariantProps } from "tailwind-variants"
import { cx } from "@/lib/utils"
const progressCircleVariants = tv({  slots: {    background: "",    circle: "",  },  variants: {    variant: {      default: {        background: "stroke-blue-200 dark:stroke-blue-500/30",        circle: "stroke-blue-500 dark:stroke-blue-500",      },      neutral: {        background: "stroke-gray-200 dark:stroke-gray-500/40",        circle: "stroke-gray-500 dark:stroke-gray-500",      },      warning: {        background: "stroke-yellow-200 dark:stroke-yellow-500/30",        circle: "stroke-yellow-500 dark:stroke-yellow-500",      },      error: {        background: "stroke-red-200 dark:stroke-red-500/30",        circle: "stroke-red-500 dark:stroke-red-500",      },      success: {        background: "stroke-emerald-200 dark:stroke-emerald-500/30",        circle: "stroke-emerald-500 dark:stroke-emerald-500",      },    },  },  defaultVariants: {    variant: "default",  },})
interface ProgressCircleProps  extends Omit<React.SVGProps<SVGSVGElement>, "value">,    VariantProps<typeof progressCircleVariants> {  value?: number  max?: number  showAnimation?: boolean  radius?: number  strokeWidth?: number  children?: React.ReactNode}
const ProgressCircle = React.forwardRef<SVGSVGElement, ProgressCircleProps>(  (    {      value = 0,      max = 100,      radius = 32,      strokeWidth = 6,      showAnimation = true,      variant,      className,      children,      ...props    }: ProgressCircleProps,    forwardedRef,  ) => {    const safeValue = Math.min(max, Math.max(value, 0))    const normalizedRadius = radius - strokeWidth / 2    const circumference = normalizedRadius * 2 * Math.PI    const offset = circumference - (safeValue / max) * circumference
    const { background, circle } = progressCircleVariants({ variant })    return (      <div        className={cx("relative")}        role="progressbar"        aria-label="Progress circle"        aria-valuenow={value}        aria-valuemin={0}        aria-valuemax={max}        data-max={max}        data-value={safeValue ?? null}        tremor-id="tremor-raw"      >        <svg          ref={forwardedRef}          width={radius * 2}          height={radius * 2}          viewBox={`0 0 ${radius * 2} ${radius * 2}`}          className={cx("-rotate-90 transform", className)}          {...props}        >          <circle            r={normalizedRadius}            cx={radius}            cy={radius}            strokeWidth={strokeWidth}            fill="transparent"            stroke=""            strokeLinecap="round"            className={cx("transition-colors ease-linear", background())}          />          {safeValue >= 0 ? (            <circle              r={normalizedRadius}              cx={radius}              cy={radius}              strokeWidth={strokeWidth}              strokeDasharray={`${circumference} ${circumference}`}              strokeDashoffset={offset}              fill="transparent"              stroke=""              strokeLinecap="round"              className={cx(                "transition-colors ease-linear",                circle(),                showAnimation &&                  "transform-gpu transition-all duration-300 ease-in-out",              )}            />          ) : null}        </svg>        <div          className={cx("absolute inset-0 flex items-center justify-center")}        >          {children}        </div>      </div>    )  },)
ProgressCircle.displayName = "ProgressCircle"
export { ProgressCircle, type ProgressCircleProps }
```

## [](#example)Example <a id="example"></a>

The ProgressCircle accepts input values ranging from 0 to 100, where 100 represents 100 percent. If no data is available or if value is equal to zero, the progress indicator is not displayed, leaving only the background.
Preview
Code
```tsx
import { ProgressCircle } from "@/components/ProgressCircle"
export const ProgressCircleExample = () => (  <div className="flex flex-wrap justify-center gap-12">    <ProgressCircle />    <ProgressCircle value={62} />  </div>)
```

## [](#example-with-variants)Example with variants <a id="example-with-variants"></a>

There are five variants.
Preview
Code
Default
Neutral
Warning
Success
Error
```tsx
import { ProgressCircle } from '@/components/ProgressCircle'
export const ProgressCircleVariantExample = () => (  <div className="flex flex-wrap justify-center gap-8">    <ProgressCircle variant="default" value={62} radius={50}>      <span className="text-sm font-medium text-gray-900 dark:text-gray-50">Default</span>    </ProgressCircle>    <ProgressCircle variant="neutral" value={62} radius={50}>      <span className="text-sm font-medium text-gray-900 dark:text-gray-50">Neutral</span>    </ProgressCircle>    <ProgressCircle variant="warning" value={62} radius={50}>      <span className="text-sm font-medium text-gray-900 dark:text-gray-50">Warning</span>    </ProgressCircle>    <ProgressCircle variant="success" value={62} radius={50}>      <span className="text-sm font-medium text-gray-900 dark:text-gray-50">Success</span>    </ProgressCircle>    <ProgressCircle variant="error" value={62} radius={50}>      <span className="text-sm font-medium text-gray-900 dark:text-gray-50">Error</span>    </ProgressCircle>  </div>)
```

## [](#example-with-children)Example with Children <a id="example-with-children"></a>

The component allows the addition of children.
Preview
Code
75%
$340/$450
Spend management control
```tsx
import { ProgressCircle } from '@/components/ProgressCircle';
export const ProgressCircleChildrenExample = () => (  <div className="flex items-center justify-center gap-x-5">    <ProgressCircle value={75}>      <span className="text-sm font-medium text-gray-900 dark:text-gray-50">        75%      </span>    </ProgressCircle>    <div>      <p className="text-sm font-medium text-gray-900 dark:text-gray-50">        $340/$450      </p>      <p className="text-sm text-gray-500 dark:text-gray-500">        Spend management control      </p>    </div>  </div>)
```

## [](#example-with-custom-strokewidth-and-radius)Example with custom strokeWidth and radius <a id="example-with-custom-strokewidth-and-radius"></a>
Preview
Code

```tsx
import { ProgressCircle } from '@/components/ProgressCircle';
export function ProgressCircleSizeExample() {  return (    <div className="flex flex-wrap items-center justify-center gap-6">      <ProgressCircle value={72} radius={16} strokeWidth={4} />      <ProgressCircle value={72} radius={25} strokeWidth={6} />      <ProgressCircle value={72} radius={40} strokeWidth={10} />      <ProgressCircle value={72} radius={45} strokeWidth={5} />      <ProgressCircle value={72} radius={50} strokeWidth={8} />    </div>  )}
```

## [](#api-reference-progresscircle)API Reference: ProgressCircle <a id="api-reference-progresscircle"></a>
number

Default: 0
"default" | "neutral" | "warning" | "error" | "success"
Default: "default"
number
Default: 32
number
Default: 6
boolean
Default: true
number
Default: 100
React.ReactNode;