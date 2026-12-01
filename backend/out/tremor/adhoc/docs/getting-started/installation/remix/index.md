---
title: Remix - Tremor
source_url: https://www.tremor.so/docs/getting-started/installation/remix
tech: tremor
version: adhoc
scraped_at: '2026-11-30T21:39:23.377013Z'
content_hash: 7421e306a7d9d9e6f2699341d833bd983e33394513ba375c7c7474cbfd8c18e4
breadcrumbs: []
parent: null
order: 4
license: null
source_type: file
extracted_at: '2026-11-30T21:39:23.377013+00:00'
---

Getting Started
# Remix

Everything you need to set up Tremor with Remix.
## [](#installation)Installation <a id="installation"></a>

Tremor is designed for React and requires React v18.2.0+
1. 
1. 1

### [](#create-a-new-remix-project)Create a new Remix project: <a id="create-a-new-remix-project"></a>
1. In our terminal, we create a new Remix project. We use git and will be installing via npm.

```bash
npx create-remix@latest my-project && cd my-project
```
2. 
2. 2

### [](#install-tailwind-css-object-object-and-its-peer-dependencies)Install Tailwind CSS v3.4.0+ and its peer dependencies <a id="install-tailwind-css-object-object-and-its-peer-dependencies"></a>

```bash
npm install -D tailwindcss@3.4.17 postcss autoprefixernpx tailwindcss init --ts -p
```
2. Create a ./app/tailwind.css file and add the @tailwind directives.

```bash
@tailwind base;@tailwind components;@tailwind utilities;
```

2. Import the tailwind.css file in your ./app/root.tsx file like so:
```tsx
import type { LinksFunction } from "@remix-run/node";import stylesheet from "~/tailwind.css?url";
export const links: LinksFunction = () => [  { rel: "stylesheet", href: stylesheet },];
```
3. 
3. 3

### [](#install-tailwindcssforms)Install @tailwindcss/forms <a id="install-tailwindcssforms"></a>

3. To install, run:
```bash
npm install -D @tailwindcss/forms
```
4. 
4. 4

### [](#update-object-object)Update globals.css <a id="update-object-object"></a>

4. In order for the animations to be applied correctly, we extend thetailwind.config.ts. We also add the @tailwindcss/forms plugin. Note that we also added the paths to the template files in the content section.
```tsx
import type { Config } from "tailwindcss"
// (Optional) Import default theme when using a custom font (Step 7)//import defaultTheme from 'tailwindcss/defaultTheme';
export default {  content: ["./app/**/*.{js,jsx,ts,tsx}"],  theme: {    extend: {      keyframes: {        hide: {          from: { opacity: "1" },          to: { opacity: "0" },        },        slideDownAndFade: {          from: { opacity: "0", transform: "translateY(-6px)" },          to: { opacity: "1", transform: "translateY(0)" },        },        slideLeftAndFade: {          from: { opacity: "0", transform: "translateX(6px)" },          to: { opacity: "1", transform: "translateX(0)" },        },        slideUpAndFade: {          from: { opacity: "0", transform: "translateY(6px)" },          to: { opacity: "1", transform: "translateY(0)" },        },        slideRightAndFade: {          from: { opacity: "0", transform: "translateX(-6px)" },          to: { opacity: "1", transform: "translateX(0)" },        },        accordionOpen: {          from: { height: "0px" },          to: { height: "var(--radix-accordion-content-height)" },        },        accordionClose: {          from: {            height: "var(--radix-accordion-content-height)",          },          to: { height: "0px" },        },        dialogOverlayShow: {          from: { opacity: "0" },          to: { opacity: "1" },        },        dialogContentShow: {          from: {            opacity: "0",            transform: "translate(-50%, -45%) scale(0.95)",          },          to: { opacity: "1", transform: "translate(-50%, -50%) scale(1)" },        },        drawerSlideLeftAndFade: {          from: { opacity: "0", transform: "translateX(100%)" },          to: { opacity: "1", transform: "translateX(0)" },        },        drawerSlideRightAndFade: {          from: { opacity: "1", transform: "translateX(0)" },          to: { opacity: "0", transform: "translateX(100%)" },        },      },      animation: {        hide: "hide 150ms cubic-bezier(0.16, 1, 0.3, 1)",        slideDownAndFade:          "slideDownAndFade 150ms cubic-bezier(0.16, 1, 0.3, 1)",        slideLeftAndFade:          "slideLeftAndFade 150ms cubic-bezier(0.16, 1, 0.3, 1)",        slideUpAndFade: "slideUpAndFade 150ms cubic-bezier(0.16, 1, 0.3, 1)",        slideRightAndFade:          "slideRightAndFade 150ms cubic-bezier(0.16, 1, 0.3, 1)",        // Accordion        accordionOpen: "accordionOpen 150ms cubic-bezier(0.87, 0, 0.13, 1)",        accordionClose: "accordionClose 150ms cubic-bezier(0.87, 0, 0.13, 1)",        // Dialog        dialogOverlayShow:          "dialogOverlayShow 150ms cubic-bezier(0.16, 1, 0.3, 1)",        dialogContentShow:          "dialogContentShow 150ms cubic-bezier(0.16, 1, 0.3, 1)",        // Drawer        drawerSlideLeftAndFade:        "drawerSlideLeftAndFade 150ms cubic-bezier(0.16, 1, 0.3, 1)",        drawerSlideRightAndFade: "drawerSlideRightAndFade 150ms ease-in",      },    },  },  plugins: [require("@tailwindcss/forms")],} satisfies Config
```
5. 
5. 5

### [](#install-dependencies)Install dependencies: <a id="install-dependencies"></a>

5. To install, run:
```bash
npm install tailwind-variants clsx tailwind-merge @remixicon/react
```

5. (Optional) If you plan to use all components, you can add all dependencies here:
```bash
npm install @radix-ui/react-accordion @radix-ui/react-checkbox @radix-ui/react-dialog @radix-ui/react-dropdown-menu @radix-ui/react-hover-card @radix-ui/react-label @radix-ui/react-navigation-menu @radix-ui/react-popover @radix-ui/react-radio-group @radix-ui/react-select @radix-ui/react-slider @radix-ui/react-slot @radix-ui/react-switch @radix-ui/react-tabs @radix-ui/react-toast @radix-ui/react-tooltip @radix-ui/react-toggle-group @radix-ui/react-toggle @internationalized/date date-fns@3.6.0 react-day-picker@8.10.1 recharts @react-aria/datepicker @react-stately/datepicker
```
6. 
6. 6

### [](#add-font-and-dark-mode-background)Add font and dark mode background: <a id="add-font-and-dark-mode-background"></a>

6. In all our examples, we use [Geist Font](https://vercel.com/font). This is not required, use any other font you like.
6. **Download** the latest [Geist.zip here](https://github.com/vercel/geist-font/releases).
6. Create a new fonts folder in your public directory. Add the variable font file from the downloaded folder.
```bash
.├── public│   └── fonts│   │   └── GeistVariableVF.woff2...
```

6. Then in the tailwind.css, add the font face:
```css
@font-face {  font-family: 'Geist Sans';  src: url('/fonts/GeistVariableVF.woff2') format('woff2');  font-style: normal;  font-weight: 100 900;}
```

6. Lastly, extend your theme with the font in your tailwind.conifg.ts. Make sure that you are also importing the default theme.
```ts
import type { Config } from 'tailwindcss'
// (Optional) Import default theme when using a custom font (Step 7)import defaultTheme from 'tailwindcss/defaultTheme';
export default {  content: ['./app/**/*.{js,jsx,ts,tsx}'],  theme: {    extend: {      fontFamily: {        sans: ['Geist Sans', ...defaultTheme.fontFamily.sans],      },      keyframes: {//...
```

6. To top if off, we recommend adding antialiasing and a default darkmode background to your root.tsx
```html
<html lang="en" className="antialiased dark:bg-gray-950">
```
7. 
7. 7

### [](#add-utilities-and-helpers)Add utilities and helpers <a id="add-utilities-and-helpers"></a>

7. Our components depend on a few utilities. You can read more about them in the Utilities section.
7. Create a new lib folder in /app. Add a new utils.ts file inside. Paste the following utilities into this file.
```tsx
// Tremor Raw cx [v0.0.0]
import clsx, { type ClassValue } from "clsx"import { twMerge } from "tailwind-merge"
export function cx(...args: ClassValue[]) {  return twMerge(clsx(...args))}
// Tremor focusInput [v0.0.2]
export const focusInput = [  // base  "focus:ring-2",  // ring color  "focus:ring-blue-200 dark:focus:ring-blue-700/30",  // border color  "focus:border-blue-500 dark:focus:border-blue-700",]
// Tremor Raw focusRing [v0.0.1]
export const focusRing = [  // base  "outline outline-offset-2 outline-0 focus-visible:outline-2",  // outline color  "outline-blue-500 dark:outline-blue-500",]
// Tremor Raw hasErrorInput [v0.0.1]
export const hasErrorInput = [  // base  "ring-2",  // border color  "border-red-500 dark:border-red-700",  // ring color  "ring-red-200 dark:ring-red-700/30",]
```

7. Next, we add the chart utilities. Add a new chartUtils.ts file and paste the following code into this file.
```tsx
// Tremor Raw chartColors [v0.1.0]
export type ColorUtility = "bg" | "stroke" | "fill" | "text"
export const chartColors = {  blue: {    bg: "bg-blue-500",    stroke: "stroke-blue-500",    fill: "fill-blue-500",    text: "text-blue-500",  },  emerald: {    bg: "bg-emerald-500",    stroke: "stroke-emerald-500",    fill: "fill-emerald-500",    text: "text-emerald-500",  },  violet: {    bg: "bg-violet-500",    stroke: "stroke-violet-500",    fill: "fill-violet-500",    text: "text-violet-500",  },  amber: {    bg: "bg-amber-500",    stroke: "stroke-amber-500",    fill: "fill-amber-500",    text: "text-amber-500",  },  gray: {    bg: "bg-gray-500",    stroke: "stroke-gray-500",    fill: "fill-gray-500",    text: "text-gray-500",  },  cyan: {    bg: "bg-cyan-500",    stroke: "stroke-cyan-500",    fill: "fill-cyan-500",    text: "text-cyan-500",  },  pink: {    bg: "bg-pink-500",    stroke: "stroke-pink-500",    fill: "fill-pink-500",    text: "text-pink-500",  },  lime: {    bg: "bg-lime-500",    stroke: "stroke-lime-500",    fill: "fill-lime-500",    text: "text-lime-500",  },  fuchsia: {    bg: "bg-fuchsia-500",    stroke: "stroke-fuchsia-500",    fill: "fill-fuchsia-500",    text: "text-fuchsia-500",  },} as const satisfies {  [color: string]: {    [key in ColorUtility]: string  }}
export type AvailableChartColorsKeys = keyof typeof chartColors
export const AvailableChartColors: AvailableChartColorsKeys[] = Object.keys(  chartColors,) as Array<AvailableChartColorsKeys>
export const constructCategoryColors = (  categories: string[],  colors: AvailableChartColorsKeys[],): Map<string, AvailableChartColorsKeys> => {  const categoryColors = new Map<string, AvailableChartColorsKeys>()  categories.forEach((category, index) => {    categoryColors.set(category, colors[index % colors.length])  })  return categoryColors}
export const getColorClassName = (  color: AvailableChartColorsKeys,  type: ColorUtility,): string => {  const fallbackColor = {    bg: "bg-gray-500",    stroke: "stroke-gray-500",    fill: "fill-gray-500",    text: "text-gray-500",  }  return chartColors[color]?.[type] ?? fallbackColor[type]}
// Tremor Raw getYAxisDomain [v0.0.0]
export const getYAxisDomain = (  autoMinValue: boolean,  minValue: number | undefined,  maxValue: number | undefined,) => {  const minDomain = autoMinValue ? "auto" : minValue ?? 0  const maxDomain = maxValue ?? "auto"  return [minDomain, maxDomain]}
// Tremor Raw hasOnlyOneValueForKey [v0.1.0]
export function hasOnlyOneValueForKey(  array: any[],  keyToCheck: string,): boolean {  const val: any[] = []
  for (const obj of array) {    if (Object.prototype.hasOwnProperty.call(obj, keyToCheck)) {      val.push(obj[keyToCheck])      if (val.length > 1) {        return false      }    }  }
  return true}
```
8. 
8. 8

### [](#notes-on-your-project-structure)Notes on your project structure <a id="notes-on-your-project-structure"></a>

8. When adding components, we recommend adding them to a components directory inside /app. Here is an example on how we'd structure our app:
```bash
.├── app│   ├── components│   │   ├── Accordion.tsx│   │   ├── Badge.tsx│   │   └── ...│   ├── entry.client.tsx│   ├── entry.server.tsx│   ├── lib│   ├── ├── chartUtils.tsx│   │   └── utils.ts│   ├── root.tsx│   ├── routes│   │   └── _index.tsx│   └── tailwind.css├── build├── package-lock.json├── package.json├── postcss.config.js├── public│   ├── fonts│   └── ...├── tailwind.config.ts├── tsconfig.json└── vite.config.ts
```

Dark mode usage:
For all examples, we use bg-gray-950 as the overall
background color. You can add this to your
\<html class="dark:bg-gray-950"\> tag.
Font smoothing (antialiasing):
On our website, we apply font smoothing and recommend you do the same. Simply
add the antialiased utility to the HTML tag 
\<html className="antialiased"\>.
Warning: 'className' is missing in props validation:
Add this inside your .eslintrc.cjs: extends:
\["@remix-run/eslint-config", "@remix-run/eslint-config/node"\]