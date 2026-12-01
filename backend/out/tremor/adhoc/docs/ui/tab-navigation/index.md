---
title: TabNavigation - Tremor
source_url: https://www.tremor.so/docs/ui/tab-navigation
tech: tremor
version: adhoc
scraped_at: '2026-11-30T21:39:20.685553Z'
content_hash: 16b15b9133e0747e47bc31565c714d080a40b14bbe0ef356ee9ef9fa19b4d235
breadcrumbs: []
parent: null
order: 29
license: null
source_type: file
extracted_at: '2026-11-30T21:39:20.685553+00:00'
---

UI
# TabNavigation

Navigation menu with links styled as tabs.
[Radix Docs](https://www.radix-ui.com/primitives/docs/components/navigation-menu)
[API Reference](https://www.radix-ui.com/primitives/docs/components/navigation-menu#api-reference)
[GitHub](https://github.com/tremorlabs/tremor/tree/main/src/components/TabNavigation)
Preview
Code
```tsx
"use client"
import { TabNavigation, TabNavigationLink } from "@/components/TabNavigation"
export const TabNavigationHero = () => (  <TabNavigation>    <TabNavigationLink href="#" active>      Home    </TabNavigationLink>    <TabNavigationLink href="#">Balances</TabNavigationLink>    <TabNavigationLink href="#">Transactions</TabNavigationLink>    <TabNavigationLink href="#">Customers</TabNavigationLink>  </TabNavigation>)
```

## [](#installation)Installation <a id="installation"></a>

1. 
1. 1

### [](#install-dependencies)Install dependencies: <a id="install-dependencies"></a>

```bash
npm install @radix-ui/react-navigation-menu
```
2. 
2. 2

### [](#add-component)Add component: <a id="add-component"></a>
2. Copy and paste the code into your project’s component directory. Do not forget to update the import paths.

```tsx
// Tremor TabNavigation [v1.0.0]
import React from "react"import * as NavigationMenuPrimitives from "@radix-ui/react-navigation-menu"
import { cx, focusRing } from "@/lib/utils"
function getSubtree(  options: { asChild: boolean | undefined; children: React.ReactNode },  content: React.ReactNode | ((children: React.ReactNode) => React.ReactNode),) {  const { asChild, children } = options  if (!asChild)    return typeof content === "function" ? content(children) : content
  const firstChild = React.Children.only(children) as React.ReactElement  return React.cloneElement(firstChild, {    children:      typeof content === "function"        ? content(firstChild.props.children)        : content,  })}
const TabNavigation = React.forwardRef<  React.ElementRef<typeof NavigationMenuPrimitives.Root>,  Omit<    React.ComponentPropsWithoutRef<typeof NavigationMenuPrimitives.Root>,    "orientation" | "defaultValue" | "dir"  >>(({ className, children, ...props }, forwardedRef) => (  <NavigationMenuPrimitives.Root    ref={forwardedRef}    {...props}    tremor-id="tremor-raw"    asChild={false}  >    <NavigationMenuPrimitives.List      className={cx(        // base        "flex items-center justify-start whitespace-nowrap border-b [scrollbar-width:none] [&::-webkit-scrollbar]:hidden",        // border color        "border-gray-200 dark:border-gray-800",        className,      )}    >      {children}    </NavigationMenuPrimitives.List>  </NavigationMenuPrimitives.Root>))
TabNavigation.displayName = "TabNavigation"
const TabNavigationLink = React.forwardRef<  React.ElementRef<typeof NavigationMenuPrimitives.Link>,  Omit<    React.ComponentPropsWithoutRef<typeof NavigationMenuPrimitives.Link>,    "onSelect"  > & { disabled?: boolean }>(({ asChild, disabled, className, children, ...props }, forwardedRef) => (  <NavigationMenuPrimitives.Item className="flex" aria-disabled={disabled}>    <NavigationMenuPrimitives.Link      aria-disabled={disabled}      className={cx(        "group relative flex shrink-0 select-none items-center justify-center",        disabled ? "pointer-events-none" : "",      )}      ref={forwardedRef}      onSelect={() => {}}      asChild={asChild}      {...props}    >      {getSubtree({ asChild, children }, (children) => (        <span          className={cx(            // base            "-mb-px flex items-center justify-center whitespace-nowrap border-b-2 border-transparent px-3 pb-2 text-sm font-medium transition-all",            // text color            "text-gray-500 dark:text-gray-500",            // hover            "group-hover:text-gray-700 dark:group-hover:text-gray-400",            // border hover            "group-hover:border-gray-300 dark:group-hover:border-gray-400",            // selected            "group-data-active:border-blue-500 group-data-active:text-blue-500",            "dark:group-data-active:border-blue-500 dark:group-data-active:text-blue-500",            // disabled            disabled              ? "pointer-events-none text-gray-300 dark:text-gray-700"              : "",            focusRing,            className,          )}        >          {children}        </span>      ))}    </NavigationMenuPrimitives.Link>  </NavigationMenuPrimitives.Item>))
TabNavigationLink.displayName = "TabNavigationLink"
export { TabNavigation, TabNavigationLink }
```

## [](#example-with-disabled-links)Example: With disabled links <a id="example-with-disabled-links"></a>
Preview
Code

```tsx
"use client"
import { TabNavigation, TabNavigationLink } from "@/components/TabNavigation"
export const TabNavigationDisabledExample = () => (  <TabNavigation>    <TabNavigationLink href="#" active>      Home    </TabNavigationLink>    <TabNavigationLink href="#">Balances</TabNavigationLink>    <TabNavigationLink href="#" disabled>      Transactions    </TabNavigationLink>    <TabNavigationLink href="#" disabled>      Customers    </TabNavigationLink>  </TabNavigation>)
```

## [](#example-with-icons)Example: With icons <a id="example-with-icons"></a>
Preview
Code

```tsx
"use client"
import {  RiBankCard2Line,  RiCustomerService2Fill,  RiExchange2Line,  RiHome2Line,} from "@remixicon/react"
import { TabNavigation, TabNavigationLink } from "@/components/TabNavigation"
export const TabNavigationWithIconsExample = () => (  <TabNavigation>    <TabNavigationLink href="#" active className="inline-flex gap-2">      <RiHome2Line className="size-4" aria-hidden="true" />      Home    </TabNavigationLink>    <TabNavigationLink href="#" className="inline-flex gap-2">      <RiBankCard2Line className="-ml-1 size-4" aria-hidden="true" />      Balances    </TabNavigationLink>    <TabNavigationLink href="#" className="inline-flex gap-2">      <RiExchange2Line className="-ml-1 size-4" aria-hidden="true" />      Transactions    </TabNavigationLink>    <TabNavigationLink href="#" className="inline-flex gap-2">      <RiCustomerService2Fill className="-ml-1 size-4" aria-hidden="true" />      Customers    </TabNavigationLink>  </TabNavigation>)
```

## [](#example-custom-routing)Example: Custom Routing <a id="example-custom-routing"></a>

```tsx
<TabNavigation>  <TabNavigationItem asChild active={pathname === "/home"}>    <Link href="/home">Home</Link>  </TabNavigationItem>  <TabNavigationItem asChild active={pathname === "/balances"}>    <Link href="/balances">Balances</Link>  </TabNavigationItem></TabNavigation>
```

## [](#api-reference-tabs)API Reference: Tabs <a id="api-reference-tabs"></a>

This component uses the [Radix UI API](https://www.radix-ui.com/primitives/docs/components/tabs#root).
Note: The orientation, defaultValue,dir, and onSelect props have been removed.
## [](#api-reference-tabnavigation)API Reference: TabNavigation <a id="api-reference-tabnavigation"></a>

This component uses the [Radix UI API](https://www.radix-ui.com/primitives/docs/components/navigation-menu#root).
## [](#api-reference-tabnavigationitem)API Reference: TabNavigationItem <a id="api-reference-tabnavigationitem"></a>

This component uses the [Radix UI API](https://www.radix-ui.com/primitives/docs/components/tabs#trigger).
Required
string
boolean
boolean