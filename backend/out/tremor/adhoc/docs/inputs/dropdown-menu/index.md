---
title: Dropdown Menu - Tremor
source_url: https://www.tremor.so/docs/inputs/dropdown-menu
tech: tremor
version: adhoc
scraped_at: '2026-11-30T21:39:28.086180Z'
content_hash: 88e508b6d77a5eadf232cfcb62a19751db9b495255f082d15d26b67d26acf602
breadcrumbs: []
parent: null
order: 10
license: null
source_type: file
extracted_at: '2026-11-30T21:39:28.086180+00:00'
---

Inputs
# Dropdown Menu

List of options or actions presented to the user.
[Radix Docs](https://www.radix-ui.com/primitives/docs/components/dropdown-menu)
[API Reference](https://www.radix-ui.com/primitives/docs/components/dropdown-menu#api-reference)
[GitHub](https://github.com/tremorlabs/tremor/tree/main/src/components/DropdownMenu)
Preview
Code
```tsx
"use client"
import React from "react"import {  RiAddCircleLine,  RiAddLine,  RiArrowUpCircleLine,  RiDiscordLine,  RiHeartPulseLine,  RiIdCardLine,  RiLogoutBoxLine,  RiMailAddLine,  RiMessageLine,  RiSettings2Line,  RiSlackLine,  RiTelegramLine,  RiUserSmileLine,  RiWhatsappLine,} from "@remixicon/react"
import { Button } from "@/components/Button"import {  DropdownMenu,  DropdownMenuContent,  DropdownMenuGroup,  DropdownMenuIconWrapper,  DropdownMenuItem,  DropdownMenuLabel,  DropdownMenuSeparator,  DropdownMenuSubMenu,  DropdownMenuSubMenuContent,  DropdownMenuSubMenuTrigger,  DropdownMenuTrigger,} from "@/components/DropdownMenu"
export const DropdownMenuHero = () => {  return (    <div className="flex justify-center">      <DropdownMenu>        <DropdownMenuTrigger asChild>          <Button variant="secondary">Open</Button>        </DropdownMenuTrigger>        <DropdownMenuContent className="min-w-56">          <DropdownMenuLabel>My Account</DropdownMenuLabel>          <DropdownMenuSeparator />
          <DropdownMenuGroup>            <DropdownMenuItem>              <span className="flex items-center gap-x-2">                <RiArrowUpCircleLine className="size-4 text-blue-500" />                <span className="text-blue-500">Upgrade</span>              </span>            </DropdownMenuItem>            <DropdownMenuItem disabled shortcut="⌘B">              <span className="flex items-center gap-x-2">                <DropdownMenuIconWrapper>                  <RiIdCardLine className="size-4 text-inherit" />                </DropdownMenuIconWrapper>                <span>Billing</span>              </span>            </DropdownMenuItem>            <DropdownMenuItem shortcut="⌘S">              <span className="flex items-center gap-x-2">                <DropdownMenuIconWrapper>                  <RiSettings2Line className="size-4 text-inherit" />                </DropdownMenuIconWrapper>                <span>Account Settings</span>              </span>            </DropdownMenuItem>          </DropdownMenuGroup>
          <DropdownMenuSeparator />
          <DropdownMenuGroup>            <DropdownMenuItem hint="Pro">              <span className="flex items-center gap-x-2">                <RiUserSmileLine className="size-4 text-inherit" />                <span>Manage workspace</span>              </span>            </DropdownMenuItem>
            <DropdownMenuSubMenu>              <DropdownMenuSubMenuTrigger>                <span className="flex items-center gap-x-2">                  <RiAddCircleLine className="size-4 text-inherit" />                  <span>Invite users</span>                </span>              </DropdownMenuSubMenuTrigger>              <DropdownMenuSubMenuContent>                <DropdownMenuItem>                  <span className="flex items-center gap-x-2">                    <RiMailAddLine className="size-4 text-inherit" />                    <span>Email</span>                  </span>                </DropdownMenuItem>
                <DropdownMenuSubMenu>                  <DropdownMenuSubMenuTrigger>                    <span className="flex items-center gap-x-2">                      <RiMessageLine className="size-4 text-inherit" />                      <span>Message</span>                    </span>                  </DropdownMenuSubMenuTrigger>                  <DropdownMenuSubMenuContent>                    <DropdownMenuItem>                      <span className="flex items-center gap-x-2">                        <RiWhatsappLine className="size-4 text-inherit" />                        <span>Whatsapp</span>                      </span>                    </DropdownMenuItem>                    <DropdownMenuItem>                      <span className="flex items-center gap-x-2">                        <RiTelegramLine className="size-4 text-inherit" />                        <span>Telegram</span>                      </span>                    </DropdownMenuItem>                    <DropdownMenuItem>                      <span className="flex items-center gap-x-2">                        <RiDiscordLine className="size-4 text-inherit" />                        <span>Discord</span>                      </span>                    </DropdownMenuItem>                    <DropdownMenuItem>                      <span className="flex items-center gap-x-2">                        <RiSlackLine className="size-4 text-inherit" />                        <span>Slack</span>                      </span>                    </DropdownMenuItem>                  </DropdownMenuSubMenuContent>                </DropdownMenuSubMenu>                <DropdownMenuSeparator />                <DropdownMenuItem>                  <span className="flex items-center gap-x-2">                    <RiAddCircleLine className="size-4 text-inherit" />                    <span>More...</span>                  </span>                </DropdownMenuItem>              </DropdownMenuSubMenuContent>            </DropdownMenuSubMenu>            <DropdownMenuItem shortcut="⌘T">              <span className="flex items-center gap-x-2">                <RiAddLine className="size-4 text-inherit" />                <span>New Workspace</span>              </span>            </DropdownMenuItem>          </DropdownMenuGroup>
          <DropdownMenuSeparator />
          <DropdownMenuItem>            <span className="flex items-center gap-x-2">              <RiHeartPulseLine className="size-4 text-inherit" />              <span>Support</span>            </span>          </DropdownMenuItem>          <DropdownMenuItem shortcut="⇧⌘Q">            <span className="flex items-center gap-x-2">              <RiLogoutBoxLine className="size-4 text-inherit" />              <span>Sign out</span>            </span>          </DropdownMenuItem>        </DropdownMenuContent>      </DropdownMenu>    </div>  )}
```

## [](#installation)Installation <a id="installation"></a>

1. 
1. 1

### [](#install-dependencies)Install dependencies: <a id="install-dependencies"></a>

```bash
npm install @radix-ui/react-dropdown-menu @remixicon/react
```
2. 
2. 2

### [](#add-component)Add component: <a id="add-component"></a>
2. Copy and paste the code into your project’s component directory. Do not forget to update the import paths.

```tsx
// Tremor Dropdown Menu [v1.0.0]
"use client"
import * as React from "react"import * as DropdownMenuPrimitives from "@radix-ui/react-dropdown-menu"import {  RiArrowRightSLine,  RiCheckboxBlankCircleLine,  RiCheckLine,  RiRadioButtonFill,} from "@remixicon/react"
import { cx } from "@/lib/utils"
const DropdownMenu = DropdownMenuPrimitives.RootDropdownMenu.displayName = "DropdownMenu"
const DropdownMenuTrigger = DropdownMenuPrimitives.TriggerDropdownMenuTrigger.displayName = "DropdownMenuTrigger"
const DropdownMenuGroup = DropdownMenuPrimitives.GroupDropdownMenuGroup.displayName = "DropdownMenuGroup"
const DropdownMenuSubMenu = DropdownMenuPrimitives.SubDropdownMenuSubMenu.displayName = "DropdownMenuSubMenu"
const DropdownMenuRadioGroup = DropdownMenuPrimitives.RadioGroupDropdownMenuRadioGroup.displayName = "DropdownMenuRadioGroup"
const DropdownMenuSubMenuTrigger = React.forwardRef<  React.ElementRef<typeof DropdownMenuPrimitives.SubTrigger>,  Omit<    React.ComponentPropsWithoutRef<typeof DropdownMenuPrimitives.SubTrigger>,    "asChild"  >>(({ className, children, ...props }, forwardedRef) => (  <DropdownMenuPrimitives.SubTrigger    ref={forwardedRef}    className={cx(      // base      "relative flex cursor-default select-none items-center rounded-sm py-1.5 pl-2 pr-1 outline-hidden transition-colors data-[state=checked]:font-semibold sm:text-sm",      // text color      "text-gray-900 dark:text-gray-50",      // disabled      "data-disabled:pointer-events-none data-disabled:text-gray-400 data-disabled:hover:bg-none dark:data-disabled:text-gray-600",      // focus      "focus-visible:bg-gray-100 data-[state=open]:bg-gray-100 dark:focus-visible:bg-gray-900 dark:data-[state=open]:bg-gray-900",      // hover      "hover:bg-gray-100 dark:hover:bg-gray-900",      //      className,    )}    {...props}  >    {children}    <RiArrowRightSLine className="ml-auto size-4 shrink-0" aria-hidden="true" />  </DropdownMenuPrimitives.SubTrigger>))DropdownMenuSubMenuTrigger.displayName = "DropdownMenuSubMenuTrigger"
const DropdownMenuSubMenuContent = React.forwardRef<  React.ElementRef<typeof DropdownMenuPrimitives.SubContent>,  React.ComponentPropsWithoutRef<typeof DropdownMenuPrimitives.SubContent>>(({ className, collisionPadding = 8, ...props }, forwardedRef) => (  <DropdownMenuPrimitives.Portal>    <DropdownMenuPrimitives.SubContent      ref={forwardedRef}      collisionPadding={collisionPadding}      className={cx(        // base        "relative z-50 overflow-hidden rounded-md border p-1 shadow-xl shadow-black/[2.5%]",        // widths        "min-w-32",        // heights        "max-h-[var(--radix-popper-available-height)]",        // background color        "bg-white dark:bg-gray-950",        // text color        "text-gray-900 dark:text-gray-50",        // border color        "border-gray-200 dark:border-gray-800",        // transition        "will-change-[transform,opacity]",        "data-[state=closed]:animate-hide",        "data-[side=bottom]:animate-slide-down-and-fade data-[side=left]:animate-slide-left-and-fade data-[side=right]:animate-slide-right-and-fade data-[side=top]:animate-slide-up-and-fade",        className,      )}      {...props}    />  </DropdownMenuPrimitives.Portal>))DropdownMenuSubMenuContent.displayName = "DropdownMenuSubMenuContent"
const DropdownMenuContent = React.forwardRef<  React.ElementRef<typeof DropdownMenuPrimitives.Content>,  React.ComponentPropsWithoutRef<typeof DropdownMenuPrimitives.Content>>(  (    {      className,      sideOffset = 8,      collisionPadding = 8,      align = "center",      loop = true,      ...props    },    forwardedRef,  ) => (    <DropdownMenuPrimitives.Portal>      <DropdownMenuPrimitives.Content        ref={forwardedRef}        className={cx(          // base          "relative z-50 overflow-hidden rounded-md border p-1 shadow-xl shadow-black/[2.5%]",          // widths          "min-w-48",          // heights          "max-h-[var(--radix-popper-available-height)]",          // background color          "bg-white dark:bg-gray-950",          // text color          "text-gray-900 dark:text-gray-50",          // border color          "border-gray-200 dark:border-gray-800",          // transition          "will-change-[transform,opacity]",          "data-[state=closed]:animate-hide",          "data-[side=bottom]:animate-slide-down-and-fade data-[side=left]:animate-slide-left-and-fade data-[side=right]:animate-slide-right-and-fade data-[side=top]:animate-slide-up-and-fade",          className,        )}        sideOffset={sideOffset}        align={align}        collisionPadding={collisionPadding}        loop={loop}        {...props}      />    </DropdownMenuPrimitives.Portal>  ),)DropdownMenuContent.displayName = "DropdownMenuContent"
const DropdownMenuItem = React.forwardRef<  React.ElementRef<typeof DropdownMenuPrimitives.Item>,  Omit<    React.ComponentPropsWithoutRef<typeof DropdownMenuPrimitives.Item>,    "asChild"  > & {    shortcut?: string    hint?: string  }>(({ className, shortcut, hint, children, ...props }, forwardedRef) => (  <DropdownMenuPrimitives.Item    ref={forwardedRef}    className={cx(      // base      "group/DropdownMenuItem relative flex cursor-pointer select-none items-center rounded-sm py-1.5 pl-2 pr-1 outline-hidden transition-colors data-[state=checked]:font-semibold sm:text-sm",      // text color      "text-gray-900 dark:text-gray-50",      // disabled      "data-disabled:pointer-events-none data-disabled:text-gray-400 data-disabled:hover:bg-none dark:data-disabled:text-gray-600",      // focus      "focus-visible:bg-gray-100 dark:focus-visible:bg-gray-900",      // hover      "hover:bg-gray-100 dark:hover:bg-gray-900",      className,    )}    tremor-id="tremor-raw"    {...props}  >    {children}    {hint && (      <span        className={cx("ml-auto pl-2 text-sm text-gray-400 dark:text-gray-600")}      >        {hint}      </span>    )}    {shortcut && (      <span        className={cx("ml-auto pl-2 text-sm text-gray-400 dark:text-gray-600")}      >        {shortcut}      </span>    )}  </DropdownMenuPrimitives.Item>))DropdownMenuItem.displayName = "DropdownMenuItem"
const DropdownMenuCheckboxItem = React.forwardRef<  React.ElementRef<typeof DropdownMenuPrimitives.CheckboxItem>,  Omit<    React.ComponentPropsWithoutRef<typeof DropdownMenuPrimitives.CheckboxItem>,    "asChild"  > & {    shortcut?: string    hint?: string  }>(  (    { className, hint, shortcut, children, checked, ...props },    forwardedRef,  ) => (    <DropdownMenuPrimitives.CheckboxItem      ref={forwardedRef}      className={cx(        // base        "relative flex cursor-pointer select-none items-center gap-x-2 rounded-sm py-1.5 pl-8 pr-1 outline-hidden transition-colors data-[state=checked]:font-semibold sm:text-sm",        // text color        "text-gray-900 dark:text-gray-50",        // disabled        "data-disabled:pointer-events-none data-disabled:text-gray-400 data-disabled:hover:bg-none dark:data-disabled:text-gray-600",        // focus        "focus-visible:bg-gray-100 dark:focus-visible:bg-gray-900",        // hover        "hover:bg-gray-100 dark:hover:bg-gray-900",        className,      )}      checked={checked}      {...props}    >      <span className="absolute left-2 flex size-4 items-center justify-center">        <DropdownMenuPrimitives.ItemIndicator>          <RiCheckLine            aria-hidden="true"            className="size-full shrink-0 text-gray-800 dark:text-gray-200"          />        </DropdownMenuPrimitives.ItemIndicator>      </span>      {children}      {hint && (        <span          className={cx(            "ml-auto text-sm font-normal text-gray-400 dark:text-gray-600",          )}        >          {hint}        </span>      )}      {shortcut && (        <span          className={cx(            "ml-auto text-sm font-normal tracking-widest text-gray-400 dark:border-gray-800 dark:text-gray-600",          )}        >          {shortcut}        </span>      )}    </DropdownMenuPrimitives.CheckboxItem>  ),)DropdownMenuCheckboxItem.displayName = "DropdownMenuCheckboxItem"
const DropdownMenuRadioItem = React.forwardRef<  React.ElementRef<typeof DropdownMenuPrimitives.RadioItem>,  Omit<    React.ComponentPropsWithoutRef<typeof DropdownMenuPrimitives.RadioItem>,    "asChild"  > & {    shortcut?: string    hint?: string  }>(({ className, hint, shortcut, children, ...props }, forwardedRef) => (  <DropdownMenuPrimitives.RadioItem    ref={forwardedRef}    className={cx(      // base      "group/DropdownMenuRadioItem relative flex cursor-pointer select-none items-center gap-x-2 rounded-sm py-1.5 pl-8 pr-1 outline-hidden transition-colors data-[state=checked]:font-semibold sm:text-sm",      // text color      "text-gray-900 dark:text-gray-50",      // disabled      "data-disabled:pointer-events-none data-disabled:text-gray-400 data-disabled:hover:bg-none dark:data-disabled:text-gray-600",      // focus      "focus-visible:bg-gray-100 dark:focus-visible:bg-gray-900",      // hover      "hover:bg-gray-100 dark:hover:bg-gray-900",      className,    )}    {...props}  >    <span className="absolute left-2 flex size-4 items-center justify-center">      <RiRadioButtonFill        aria-hidden="true"        className="size-full shrink-0 text-blue-500 group-data-[state=checked]/DropdownMenuRadioItem:flex group-data-[state=unchecked]/DropdownMenuRadioItem:hidden dark:text-blue-500"      />      <RiCheckboxBlankCircleLine        aria-hidden="true"        className="size-full shrink-0 text-gray-300 group-data-[state=unchecked]/DropdownMenuRadioItem:flex group-data-[state=checked]/DropdownMenuRadioItem:hidden dark:text-gray-700"      />    </span>    {children}    {hint && (      <span        className={cx(          "ml-auto text-sm font-normal text-gray-400 dark:text-gray-600",        )}      >        {hint}      </span>    )}    {shortcut && (      <span        className={cx(          "ml-auto text-sm font-normal tracking-widest text-gray-400 dark:border-gray-800 dark:text-gray-600",        )}      >        {shortcut}      </span>    )}  </DropdownMenuPrimitives.RadioItem>))DropdownMenuRadioItem.displayName = "DropdownMenuRadioItem"
const DropdownMenuLabel = React.forwardRef<  React.ElementRef<typeof DropdownMenuPrimitives.Label>,  React.ComponentPropsWithoutRef<typeof DropdownMenuPrimitives.Label>>(({ className, ...props }, forwardedRef) => (  <DropdownMenuPrimitives.Label    ref={forwardedRef}    className={cx(      // base      "px-2 py-2 text-xs font-medium tracking-wide",      // text color      "text-gray-500 dark:text-gray-500",      className,    )}    {...props}  />))DropdownMenuLabel.displayName = "DropdownMenuLabel"
const DropdownMenuSeparator = React.forwardRef<  React.ElementRef<typeof DropdownMenuPrimitives.Separator>,  React.ComponentPropsWithoutRef<typeof DropdownMenuPrimitives.Separator>>(({ className, ...props }, forwardedRef) => (  <DropdownMenuPrimitives.Separator    ref={forwardedRef}    className={cx(      "-mx-1 my-1 h-px border-t border-gray-200 dark:border-gray-800",      className,    )}    {...props}  />))DropdownMenuSeparator.displayName = "DropdownMenuSeparator"
const DropdownMenuIconWrapper = ({  className,  ...props}: React.HTMLAttributes<HTMLSpanElement>) => {  return (    <div      className={cx(        // text color        "text-gray-600 dark:text-gray-400",        // disabled        "group-data-disabled/DropdownMenuItem:text-gray-400 dark:group-data-disabled/DropdownMenuItem:text-gray-700",        className,      )}      {...props}    />  )}DropdownMenuIconWrapper.displayName = "DropdownMenuIconWrapper"
export {  DropdownMenu,  DropdownMenuTrigger,  DropdownMenuSubMenuTrigger,  DropdownMenuSubMenu,  DropdownMenuSubMenuContent,  DropdownMenuGroup,  DropdownMenuContent,  DropdownMenuItem,  DropdownMenuRadioGroup,  DropdownMenuRadioItem,  DropdownMenuCheckboxItem,  DropdownMenuIconWrapper,  DropdownMenuLabel,  DropdownMenuSeparator,}
```
3. 
3. 3

### [](#update-object-object)Update globals.css <a id="update-object-object"></a>

```tsx
@theme {  --animate-hide: hide 150ms cubic-bezier(0.16, 1, 0.3, 1);  --animate-slide-down-and-fade: slideDownAndFade 150ms cubic-bezier(0.16, 1, 0.3, 1);  --animate-slide-left-and-fade: slideLeftAndFade 150ms cubic-bezier(0.16, 1, 0.3, 1);  --animate-slide-up-and-fade: slideUpAndFade 150ms cubic-bezier(0.16, 1, 0.3, 1);  --animate-slide-right-and-fade: slideRightAndFade 150ms cubic-bezier(0.16, 1, 0.3, 1);
  @keyframes hide {    from {      opacity: 1;    }    to {      opacity: 0;    }  }  @keyframes slideDownAndFade {    from {      opacity: 0;      transform: translateY(-6px);    }    to {      opacity: 1;      transform: translateY(0);    }  }  @keyframes slideLeftAndFade {    from {      opacity: 0;      transform: translateX(6px);    }    to {      opacity: 1;      transform: translateX(0);    }  }  @keyframes slideUpAndFade {    from {      opacity: 0;      transform: translateY(6px);    }    to {      opacity: 1;      transform: translateY(0);    }  }  @keyframes slideRightAndFade {    from {      opacity: 0;      transform: translateX(-6px);    }    to {      opacity: 1;      transform: translateX(0);    }  }}
```

## [](#example-simple)Example: Simple <a id="example-simple"></a>
Preview
Code

```tsx
"use client"
import React from "react"
import { Button } from "@/components/Button"import {  DropdownMenu,  DropdownMenuContent,  DropdownMenuGroup,  DropdownMenuItem,  DropdownMenuLabel,  DropdownMenuSeparator,  DropdownMenuTrigger,} from "@/components/DropdownMenu"
export const DropdownMenuSimpleExample = () => {  return (    <div className="flex justify-center">      <DropdownMenu>        <DropdownMenuTrigger asChild>          <Button variant="secondary">Open</Button>        </DropdownMenuTrigger>        <DropdownMenuContent>          <DropdownMenuLabel>My Account</DropdownMenuLabel>          <DropdownMenuSeparator />
          <DropdownMenuGroup>            <DropdownMenuItem shortcut="⌘S">Account Settings</DropdownMenuItem>          </DropdownMenuGroup>
          <DropdownMenuSeparator />
          <DropdownMenuGroup>            <DropdownMenuItem hint="Pro">Manage workspace</DropdownMenuItem>
            <DropdownMenuItem shortcut="⌘T">New Workspace</DropdownMenuItem>          </DropdownMenuGroup>
          <DropdownMenuSeparator />
          <DropdownMenuItem>Support</DropdownMenuItem>          <DropdownMenuItem shortcut="⇧⌘Q">Sign out</DropdownMenuItem>        </DropdownMenuContent>      </DropdownMenu>    </div>  )}
```

## [](#example-with-radioitem)Example: With RadioItem <a id="example-with-radioitem"></a>
Preview
Code

```tsx
"use client"
import React from "react"
import { Button } from "@/components/Button"import {  DropdownMenu,  DropdownMenuContent,  DropdownMenuGroup,  DropdownMenuLabel,  DropdownMenuRadioGroup,  DropdownMenuRadioItem,  DropdownMenuSeparator,  DropdownMenuTrigger,} from "@/components/DropdownMenu"
export const DropdownMenuRadioExample = () => {  const [sort, setSort] = React.useState("alpha")  return (    <div className="flex justify-center">      <DropdownMenu>        <DropdownMenuTrigger asChild>          <Button variant="secondary">Open</Button>        </DropdownMenuTrigger>        <DropdownMenuContent>          <DropdownMenuLabel>Sorting</DropdownMenuLabel>
          <DropdownMenuSeparator />
          <DropdownMenuGroup>            <DropdownMenuRadioGroup value={sort} onValueChange={setSort}>              <DropdownMenuRadioItem value="alpha" hint="A–Z">                Alphabetical              </DropdownMenuRadioItem>              <DropdownMenuRadioItem value="alpha-reverse" hint="Z-A">                Reverse Alphabetical              </DropdownMenuRadioItem>              <DropdownMenuRadioItem value="asc" hint="1-99">                Created At              </DropdownMenuRadioItem>            </DropdownMenuRadioGroup>          </DropdownMenuGroup>        </DropdownMenuContent>      </DropdownMenu>    </div>  )}
```

## [](#example-with-checkboxitem)Example: With CheckboxItem <a id="example-with-checkboxitem"></a>
Preview
Code

```tsx
"use client"
import React from "react"import { DropdownMenuCheckboxItemProps } from "@radix-ui/react-dropdown-menu"
import { Button } from "@/components/Button"import {  DropdownMenu,  DropdownMenuCheckboxItem,  DropdownMenuContent,  DropdownMenuLabel,  DropdownMenuSeparator,  DropdownMenuTrigger,} from "@/components/DropdownMenu"
type Checked = DropdownMenuCheckboxItemProps["checked"]
export const DropdownMenuCheckboxExample = () => {  const [showStatusBar, setShowStatusBar] = React.useState<Checked>(true)  const [showActivityBar, setShowActivityBar] = React.useState<Checked>(true)  const [showPanel, setShowPanel] = React.useState<Checked>(false)  return (    <div className="flex justify-center">      <DropdownMenu>        <DropdownMenuTrigger asChild>          <Button variant="secondary">Open</Button>        </DropdownMenuTrigger>        <DropdownMenuContent>          <DropdownMenuLabel>Layout</DropdownMenuLabel>          <DropdownMenuSeparator />          <DropdownMenuCheckboxItem            checked={showStatusBar}            onCheckedChange={setShowStatusBar}            hint="Pro"          >            Show status bar          </DropdownMenuCheckboxItem>          <DropdownMenuCheckboxItem            checked={showActivityBar}            onCheckedChange={setShowActivityBar}          >            Show activity bar          </DropdownMenuCheckboxItem>          <DropdownMenuCheckboxItem            checked={showPanel}            onCheckedChange={setShowPanel}            hint="Base"          >            Show panel          </DropdownMenuCheckboxItem>        </DropdownMenuContent>      </DropdownMenu>    </div>  )}
```

## [](#api-reference-dropdownmenu)API Reference: DropdownMenu <a id="api-reference-dropdownmenu"></a>

This component uses the [Radix UI API](https://www.radix-ui.com/primitives/docs/components/dropdown-menu#api-reference).
## [](#api-reference-dropdownmenutrigger)API Reference: DropdownMenuTrigger <a id="api-reference-dropdownmenutrigger"></a>

This component uses the [Radix UI API](https://www.radix-ui.com/primitives/docs/components/dropdown-menu#trigger).
## [](#api-reference-dropdownmenusubmenutrigger)API Reference: DropdownMenuSubMenuTrigger <a id="api-reference-dropdownmenusubmenutrigger"></a>

This component uses the [Radix UI API](https://www.radix-ui.com/primitives/docs/components/dropdown-menu#subtrigger).
## [](#api-reference-dropdownmenusubmenu)API Reference: DropdownMenuSubMenu <a id="api-reference-dropdownmenusubmenu"></a>

This component uses the [Radix UI API](https://www.radix-ui.com/primitives/docs/components/dropdown-menu#sub).
## [](#api-reference-dropdownmenusubmenucontent)API Reference: DropdownMenuSubMenuContent <a id="api-reference-dropdownmenusubmenucontent"></a>

This component uses the [Radix UI API](https://www.radix-ui.com/primitives/docs/components/dropdown-menu#subcontent).
## [](#api-reference-dropdownmenugroup)API Reference: DropdownMenuGroup <a id="api-reference-dropdownmenugroup"></a>

This component uses the [Radix UI API](https://www.radix-ui.com/primitives/docs/components/dropdown-menu#group).
## [](#api-reference-dropdownmenucontent)API Reference: DropdownMenuContent <a id="api-reference-dropdownmenucontent"></a>

This component uses the [Radix UI API](https://www.radix-ui.com/primitives/docs/components/dropdown-menu#content).
## [](#api-reference-dropdownmenuitem)API Reference: DropdownMenuItem <a id="api-reference-dropdownmenuitem"></a>

This component uses the [Radix UI API](https://www.radix-ui.com/primitives/docs/components/dropdown-menu#item).
Note that asChild is omitted.
string
string
## [](#api-reference-dropdownmenuradiogroup)API Reference: DropdownMenuRadioGroup <a id="api-reference-dropdownmenuradiogroup"></a>

This component uses the [Radix UI API](https://www.radix-ui.com/primitives/docs/components/dropdown-menu#radiogroup).
## [](#api-reference-dropdownmenuradioitem)API Reference: DropdownMenuRadioItem <a id="api-reference-dropdownmenuradioitem"></a>

This component uses the [Radix UI API](https://www.radix-ui.com/primitives/docs/components/dropdown-menu#radioitem).
Note that asChild is omitted.
string
string
## [](#api-reference-dropdownmenucheckboxitem)API Reference: DropdownMenuCheckboxItem <a id="api-reference-dropdownmenucheckboxitem"></a>

This component uses the [Radix UI API](https://www.radix-ui.com/primitives/docs/components/dropdown-menu#checkboxitem).
Note that asChild is omitted.
string
string
## [](#api-reference-dropdownmenuiconwrapper)API Reference: DropdownMenuIconWrapper <a id="api-reference-dropdownmenuiconwrapper"></a>

This component extens an HTML "div".
## [](#api-reference-dropdownmenulabel)API Reference: DropdownMenuLabel <a id="api-reference-dropdownmenulabel"></a>

This component uses the [Radix UI API](https://www.radix-ui.com/primitives/docs/components/dropdown-menu#label).
## [](#api-reference-dropdownmenuseparator)API Reference: DropdownMenuSeparator <a id="api-reference-dropdownmenuseparator"></a>

This component uses the [Radix UI API](https://www.radix-ui.com/primitives/docs/components/dropdown-menu#separator).