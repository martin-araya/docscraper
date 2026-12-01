---
title: Calendar - Tremor
source_url: https://www.tremor.so/docs/inputs/calendar
tech: tremor
version: adhoc
scraped_at: '2026-11-30T21:39:26.043458Z'
content_hash: 899e623f619025d4377c68d37f23592a106236f28b3fb06ff1cc4f5e67894c04
breadcrumbs: []
parent: null
order: 6
license: null
source_type: file
extracted_at: '2026-11-30T21:39:26.043458+00:00'
---

Inputs
# Calendar

A component for entering and editing a single date or a range of dates.
[React Day Picker](https://react-day-picker.js.org)
[API Reference](https://react-day-picker.js.org/reference)
[GitHub](https://github.com/tremorlabs/tremor/tree/main/src/components/Calendar)
Preview
Code
December 2025
```mermaid
block-beta
columns 7
  h_0["<b>Mo</b>"]
  h_1["<b>Tu</b>"]
  h_2["<b>We</b>"]
  h_3["<b>Th</b>"]
  h_4["<b>Fr</b>"]
  h_5["<b>Sa</b>"]
  h_6["<b>Su</b>"]
  c_0_0["1"]
  c_0_1["2"]
  c_0_2["3"]
  c_0_3["4"]
  c_0_4["5"]
  c_0_5["6"]
  c_0_6["7"]
  c_1_0["8"]
  c_1_1["9"]
  c_1_2["10"]
  c_1_3["11"]
  c_1_4["12"]
  c_1_5["13"]
  c_1_6["14"]
  c_2_0["15"]
  c_2_1["16"]
  c_2_2["17"]
  c_2_3["18"]
  c_2_4["19"]
  c_2_5["20"]
  c_2_6["21"]
  c_3_0["22"]
  c_3_1["23"]
  c_3_2["24"]
  c_3_3["25"]
  c_3_4["26"]
  c_3_5["27"]
  c_3_6["28"]
  c_4_0["29"]
  c_4_1["30"]
  c_4_2["31"]
  c_4_3["1"]
  c_4_4["2"]
  c_4_5["3"]
  c_4_6["4"]
```

| Mo | Tu | We | Th | Fr | Sa | Su |
|---|---|---|---|---|---|---|
| 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| 8 | 9 | 10 | 11 | 12 | 13 | 14 |
| 15 | 16 | 17 | 18 | 19 | 20 | 21 |
| 22 | 23 | 24 | 25 | 26 | 27 | 28 |
| 29 | 30 | 31 | 1 | 2 | 3 | 4 |


Selected Date: None
```tsx
"use client"
import React from "react"import { DateRange } from "react-day-picker"
import { Calendar } from "@/components/Calendar"import { Label } from "@/components/Label"import { Switch } from "@/components/Switch"
export const CalendarHero = () => {  const [date, setDate] = React.useState<Date | undefined>(undefined)  const [dateRange, setDateRange] = React.useState<DateRange | undefined>(    undefined,  )  const [mode, setMode] = React.useState<"single" | "range">("single")  return (    <div className="flex flex-col items-center gap-6">      <div className="flex items-center gap-2">        <Switch          size="small"          id="range-switch"          checked={mode === "single" ? false : true}          onCheckedChange={() => {            setMode(mode === "single" ? "range" : "single")          }}        />        <Label htmlFor="range-switch">Range selection & multiple months</Label>      </div>      <>        {mode === "single" && (          <div className="flex flex-col items-center gap-y-4">            <Calendar selected={date} onSelect={setDate} />            <p className="rounded-sm bg-gray-100 p-2 text-sm text-gray-500 dark:bg-gray-800 dark:text-gray-300">              Selected Date: {date ? date.toLocaleDateString() : "None"}            </p>          </div>        )}        {mode === "range" && (          <div className="flex flex-col items-center gap-y-4">            <Calendar              mode="range"              numberOfMonths={2}              selected={dateRange}              onSelect={setDateRange}            />            <p className="rounded-sm bg-gray-100 p-2 text-sm text-gray-500 dark:bg-gray-800 dark:text-gray-300">              Selected Range:{" "}              {dateRange                ? `${dateRange.from?.toLocaleDateString()} – ${dateRange.to?.toLocaleDateString() ?? ""}`                : "None"}            </p>          </div>        )}      </>    </div>  )}
```

## [](#installation)Installation <a id="installation"></a>

1. 
1. 1

### [](#install-dependencies)Install dependencies: <a id="install-dependencies"></a>

```bash
npm install react-day-picker@8.10.1 date-fns @remixicon/react
```
2. 
2. 2

### [](#add-component)Add component: <a id="add-component"></a>
2. Copy and paste the code into your project’s component directory. Do not forget to update the import paths.

```tsx
// Tremor Calendar [v1.0.0]
"use client"
import * as React from "react"import {  RiArrowLeftDoubleLine,  RiArrowLeftSLine,  RiArrowRightDoubleLine,  RiArrowRightSLine,} from "@remixicon/react"import { addYears, format, isSameMonth } from "date-fns"import {  DayPicker,  useDayPicker,  useDayRender,  useNavigation,  type DayPickerRangeProps,  type DayPickerSingleProps,  type DayProps,  type Matcher,} from "react-day-picker"
import { cx, focusRing } from "@/lib/utils"
interface NavigationButtonProps  extends React.HTMLAttributes<HTMLButtonElement> {  onClick: () => void  icon: React.ElementType  disabled?: boolean}
const NavigationButton = React.forwardRef<  HTMLButtonElement,  NavigationButtonProps>(  (    { onClick, icon, disabled, ...props }: NavigationButtonProps,    forwardedRef,  ) => {    const Icon = icon    return (      <button        ref={forwardedRef}        type="button"        disabled={disabled}        className={cx(          "flex size-8 shrink-0 select-none items-center justify-center rounded-sm border p-1 outline-hidden transition sm:size-[30px]",          // text color          "text-gray-600 hover:text-gray-800",          "dark:text-gray-400 dark:hover:text-gray-200",          // border color          "border-gray-300 dark:border-gray-800",          // background color          "hover:bg-gray-50 active:bg-gray-100",          "dark:hover:bg-gray-900 dark:active:bg-gray-800",          // disabled          "disabled:pointer-events-none",          "disabled:border-gray-200 dark:disabled:border-gray-800",          "disabled:text-gray-400 dark:disabled:text-gray-600",          focusRing,        )}        onClick={onClick}        {...props}      >        <Icon className="size-full shrink-0" />      </button>    )  },)
NavigationButton.displayName = "NavigationButton"
type OmitKeys<T, K extends keyof T> = {  [P in keyof T as P extends K ? never : P]: T[P]}
type KeysToOmit = "showWeekNumber" | "captionLayout" | "mode"
type SingleProps = OmitKeys<DayPickerSingleProps, KeysToOmit>type RangeProps = OmitKeys<DayPickerRangeProps, KeysToOmit>
type CalendarProps =  | ({      mode: "single"    } & SingleProps)  | ({      mode?: undefined    } & SingleProps)  | ({      mode: "range"    } & RangeProps)
const Calendar = ({  mode = "single",  weekStartsOn = 1,  numberOfMonths = 1,  enableYearNavigation = false,  disableNavigation,  locale,  className,  classNames,  ...props}: CalendarProps & { enableYearNavigation?: boolean }) => {  return (    <DayPicker      mode={mode}      weekStartsOn={weekStartsOn}      numberOfMonths={numberOfMonths}      locale={locale}      showOutsideDays={numberOfMonths === 1}      className={cx(className)}      classNames={{        months: "flex space-y-0",        month: "space-y-4 p-3",        nav: "gap-1 flex items-center rounded-full size-full justify-between p-4",        table: "w-full border-collapse space-y-1",        head_cell:          "w-9 font-medium text-sm sm:text-xs text-center text-gray-400 dark:text-gray-600 pb-2",        row: "w-full mt-0.5",        cell: cx(          "relative p-0 text-center focus-within:relative",          "text-gray-900 dark:text-gray-50",        ),        day: cx(          "size-9 rounded-sm text-sm focus:z-10",          "text-gray-900 dark:text-gray-50",          "hover:bg-gray-200 dark:hover:bg-gray-700",          focusRing,        ),        day_today: "font-semibold",        day_selected: cx(          "rounded-sm",          "aria-selected:bg-blue-500 aria-selected:text-white",          "dark:aria-selected:bg-blue-500 dark:aria-selected:text-white",        ),        day_disabled:          "text-gray-300! dark:text-gray-700! line-through disabled:hover:bg-transparent",        day_outside: "text-gray-400 dark:text-gray-600",        day_range_middle: cx(          "rounded-none!",          "aria-selected:bg-gray-100! aria-selected:text-gray-900!",          "dark:aria-selected:bg-gray-900! dark:aria-selected:text-gray-50!",        ),        day_range_start: "rounded-r-none rounded-l!",        day_range_end: "rounded-l-none rounded-r!",        day_hidden: "invisible",        ...classNames,      }}      components={{        IconLeft: () => (          <RiArrowLeftSLine aria-hidden="true" className="size-4" />        ),        IconRight: () => (          <RiArrowRightSLine aria-hidden="true" className="size-4" />        ),        Caption: ({ ...props }) => {          const {            goToMonth,            nextMonth,            previousMonth,            currentMonth,            displayMonths,          } = useNavigation()          const { numberOfMonths, fromDate, toDate } = useDayPicker()
          const displayIndex = displayMonths.findIndex((month) =>            isSameMonth(props.displayMonth, month),          )          const isFirst = displayIndex === 0          const isLast = displayIndex === displayMonths.length - 1
          const hideNextButton = numberOfMonths > 1 && (isFirst || !isLast)          const hidePreviousButton = numberOfMonths > 1 && (isLast || !isFirst)
          const goToPreviousYear = () => {            const targetMonth = addYears(currentMonth, -1)            if (              previousMonth &&              (!fromDate || targetMonth.getTime() >= fromDate.getTime())            ) {              goToMonth(targetMonth)            }          }
          const goToNextYear = () => {            const targetMonth = addYears(currentMonth, 1)            if (              nextMonth &&              (!toDate || targetMonth.getTime() <= toDate.getTime())            ) {              goToMonth(targetMonth)            }          }
          return (            <div className="flex items-center justify-between">              <div className="flex items-center gap-1">                {enableYearNavigation && !hidePreviousButton && (                  <NavigationButton                    disabled={                      disableNavigation ||                      !previousMonth ||                      (fromDate &&                        addYears(currentMonth, -1).getTime() <                          fromDate.getTime())                    }                    aria-label="Go to previous year"                    onClick={goToPreviousYear}                    icon={RiArrowLeftDoubleLine}                  />                )}                {!hidePreviousButton && (                  <NavigationButton                    disabled={disableNavigation || !previousMonth}                    aria-label="Go to previous month"                    onClick={() => previousMonth && goToMonth(previousMonth)}                    icon={RiArrowLeftSLine}                  />                )}              </div>
              <div                role="presentation"                aria-live="polite"                className="text-sm font-medium capitalize tabular-nums text-gray-900 dark:text-gray-50"              >                {format(props.displayMonth, "LLLL yyy", { locale })}              </div>
              <div className="flex items-center gap-1">                {!hideNextButton && (                  <NavigationButton                    disabled={disableNavigation || !nextMonth}                    aria-label="Go to next month"                    onClick={() => nextMonth && goToMonth(nextMonth)}                    icon={RiArrowRightSLine}                  />                )}                {enableYearNavigation && !hideNextButton && (                  <NavigationButton                    disabled={                      disableNavigation ||                      !nextMonth ||                      (toDate &&                        addYears(currentMonth, 1).getTime() > toDate.getTime())                    }                    aria-label="Go to next year"                    onClick={goToNextYear}                    icon={RiArrowRightDoubleLine}                  />                )}              </div>            </div>          )        },        Day: ({ date, displayMonth }: DayProps) => {          const buttonRef = React.useRef<HTMLButtonElement>(null)          const { activeModifiers, buttonProps, divProps, isButton, isHidden } =            useDayRender(date, displayMonth, buttonRef)
          const { selected, today, disabled, range_middle } = activeModifiers
          if (isHidden) {            return <></>          }
          if (!isButton) {            return (              <div                {...divProps}                className={cx(                  "flex items-center justify-center",                  divProps.className,                )}              />            )          }
          const {            children: buttonChildren,            className: buttonClassName,            ...buttonPropsRest          } = buttonProps
          return (            <button              ref={buttonRef}              {...buttonPropsRest}              type="button"              className={cx("relative", buttonClassName)}            >              {buttonChildren}              {today && (                <span                  className={cx(                    "absolute inset-x-1/2 bottom-1.5 h-0.5 w-4 -translate-x-1/2 rounded-[2px]",                    {                      "bg-blue-500 dark:bg-blue-500": !selected,                      "bg-white! dark:bg-gray-950!": selected,                      "bg-gray-400! dark:bg-gray-600!":                        selected && range_middle,                      "bg-gray-400 text-gray-400 dark:bg-gray-400 dark:text-gray-600":                        disabled,                    },                  )}                />              )}            </button>          )        },      }}      tremor-id="tremor-raw"      {...(props as SingleProps & RangeProps)}    />  )}
Calendar.displayName = "Calendar"
export { Calendar, type Matcher }
```

## [](#example-with-year-navigation)Example: With year navigation <a id="example-with-year-navigation"></a>
Preview
Code
December 2025

```mermaid
block-beta
columns 7
  h_0["<b>Mo</b>"]
  h_1["<b>Tu</b>"]
  h_2["<b>We</b>"]
  h_3["<b>Th</b>"]
  h_4["<b>Fr</b>"]
  h_5["<b>Sa</b>"]
  h_6["<b>Su</b>"]
  c_0_0["1"]
  c_0_1["2"]
  c_0_2["3"]
  c_0_3["4"]
  c_0_4["5"]
  c_0_5["6"]
  c_0_6["7"]
  c_1_0["8"]
  c_1_1["9"]
  c_1_2["10"]
  c_1_3["11"]
  c_1_4["12"]
  c_1_5["13"]
  c_1_6["14"]
  c_2_0["15"]
  c_2_1["16"]
  c_2_2["17"]
  c_2_3["18"]
  c_2_4["19"]
  c_2_5["20"]
  c_2_6["21"]
  c_3_0["22"]
  c_3_1["23"]
  c_3_2["24"]
  c_3_3["25"]
  c_3_4["26"]
  c_3_5["27"]
  c_3_6["28"]
  c_4_0["29"]
  c_4_1["30"]
  c_4_2["31"]
  c_4_3["1"]
  c_4_4["2"]
  c_4_5["3"]
  c_4_6["4"]
```

| Mo | Tu | We | Th | Fr | Sa | Su |
|---|---|---|---|---|---|---|
| 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| 8 | 9 | 10 | 11 | 12 | 13 | 14 |
| 15 | 16 | 17 | 18 | 19 | 20 | 21 |
| 22 | 23 | 24 | 25 | 26 | 27 | 28 |
| 29 | 30 | 31 | 1 | 2 | 3 | 4 |


Selected Date: None
```tsx
"use client"
import React from "react"import { Calendar } from "@/components/Calendar"
export const CalendarYearNavigationExample = () => {  const [date, setDate] = React.useState<Date | undefined>(undefined)  return (    <div className="flex flex-col items-center gap-y-4">      <Calendar enableYearNavigation selected={date} onSelect={setDate} />      <p className="rounded-sm bg-gray-100 p-2 text-sm text-gray-500 dark:bg-gray-800 dark:text-gray-300">        Selected Date: {date ? date.toLocaleDateString() : "None"}      </p>    </div>  )}
```

## [](#example-with-disabled-navigation)Example: With disabled navigation <a id="example-with-disabled-navigation"></a>
Preview
Code
December 2025

```mermaid
block-beta
columns 7
  h_0["<b>Mo</b>"]
  h_1["<b>Tu</b>"]
  h_2["<b>We</b>"]
  h_3["<b>Th</b>"]
  h_4["<b>Fr</b>"]
  h_5["<b>Sa</b>"]
  h_6["<b>Su</b>"]
  c_0_0["1"]
  c_0_1["2"]
  c_0_2["3"]
  c_0_3["4"]
  c_0_4["5"]
  c_0_5["6"]
  c_0_6["7"]
  c_1_0["8"]
  c_1_1["9"]
  c_1_2["10"]
  c_1_3["11"]
  c_1_4["12"]
  c_1_5["13"]
  c_1_6["14"]
  c_2_0["15"]
  c_2_1["16"]
  c_2_2["17"]
  c_2_3["18"]
  c_2_4["19"]
  c_2_5["20"]
  c_2_6["21"]
  c_3_0["22"]
  c_3_1["23"]
  c_3_2["24"]
  c_3_3["25"]
  c_3_4["26"]
  c_3_5["27"]
  c_3_6["28"]
  c_4_0["29"]
  c_4_1["30"]
  c_4_2["31"]
  c_4_3["1"]
  c_4_4["2"]
  c_4_5["3"]
  c_4_6["4"]
```

| Mo | Tu | We | Th | Fr | Sa | Su |
|---|---|---|---|---|---|---|
| 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| 8 | 9 | 10 | 11 | 12 | 13 | 14 |
| 15 | 16 | 17 | 18 | 19 | 20 | 21 |
| 22 | 23 | 24 | 25 | 26 | 27 | 28 |
| 29 | 30 | 31 | 1 | 2 | 3 | 4 |


Selected Date: None
```tsx
"use client"
import React from "react"import { Calendar } from "@/components/Calendar"
export const CalendarDisableNavigationExample = () => {  const [date, setDate] = React.useState<Date | undefined>(undefined)  return (    <div className="flex flex-col items-center gap-y-4">      <Calendar        enableYearNavigation        disableNavigation={true}        selected={date}        onSelect={setDate}      />      <p className="rounded-sm bg-gray-100 p-2 text-sm text-gray-500 dark:bg-gray-800 dark:text-gray-300">        Selected Date: {date ? date.toLocaleDateString() : "None"}      </p>    </div>  )}
```

## [](#example-with-range-and-two-months)Example: With range and two months <a id="example-with-range-and-two-months"></a>
Preview
Code
December 2025

```mermaid
block-beta
columns 7
  h_0["<b>Mo</b>"]
  h_1["<b>Tu</b>"]
  h_2["<b>We</b>"]
  h_3["<b>Th</b>"]
  h_4["<b>Fr</b>"]
  h_5["<b>Sa</b>"]
  h_6["<b>Su</b>"]
  c_0_0["1"]
  c_0_1["2"]
  c_0_2["3"]
  c_0_3["4"]
  c_0_4["5"]
  c_0_5["6"]
  c_0_6["7"]
  c_1_0["8"]
  c_1_1["9"]
  c_1_2["10"]
  c_1_3["11"]
  c_1_4["12"]
  c_1_5["13"]
  c_1_6["14"]
  c_2_0["15"]
  c_2_1["16"]
  c_2_2["17"]
  c_2_3["18"]
  c_2_4["19"]
  c_2_5["20"]
  c_2_6["21"]
  c_3_0["22"]
  c_3_1["23"]
  c_3_2["24"]
  c_3_3["25"]
  c_3_4["26"]
  c_3_5["27"]
  c_3_6["28"]
  c_4_0["29"]
  c_4_1["30"]
  c_4_2["31"]
  c_4_3["-"]
  c_4_4["-"]
  c_4_5["-"]
  c_4_6["-"]
```

| Mo | Tu | We | Th | Fr | Sa | Su |
|---|---|---|---|---|---|---|
| 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| 8 | 9 | 10 | 11 | 12 | 13 | 14 |
| 15 | 16 | 17 | 18 | 19 | 20 | 21 |
| 22 | 23 | 24 | 25 | 26 | 27 | 28 |
| 29 | 30 | 31 |  |  |  |  |

January 2026

```mermaid
block-beta
columns 7
  h_0["<b>Mo</b>"]
  h_1["<b>Tu</b>"]
  h_2["<b>We</b>"]
  h_3["<b>Th</b>"]
  h_4["<b>Fr</b>"]
  h_5["<b>Sa</b>"]
  h_6["<b>Su</b>"]
  c_0_0["-"]
  c_0_1["-"]
  c_0_2["-"]
  c_0_3["1"]
  c_0_4["2"]
  c_0_5["3"]
  c_0_6["4"]
  c_1_0["5"]
  c_1_1["6"]
  c_1_2["7"]
  c_1_3["8"]
  c_1_4["9"]
  c_1_5["10"]
  c_1_6["11"]
  c_2_0["12"]
  c_2_1["13"]
  c_2_2["14"]
  c_2_3["15"]
  c_2_4["16"]
  c_2_5["17"]
  c_2_6["18"]
  c_3_0["19"]
  c_3_1["20"]
  c_3_2["21"]
  c_3_3["22"]
  c_3_4["23"]
  c_3_5["24"]
  c_3_6["25"]
  c_4_0["26"]
  c_4_1["27"]
  c_4_2["28"]
  c_4_3["29"]
  c_4_4["30"]
  c_4_5["31"]
  c_4_6["-"]
```

| Mo | Tu | We | Th | Fr | Sa | Su |
|---|---|---|---|---|---|---|
|  |  |  | 1 | 2 | 3 | 4 |
| 5 | 6 | 7 | 8 | 9 | 10 | 11 |
| 12 | 13 | 14 | 15 | 16 | 17 | 18 |
| 19 | 20 | 21 | 22 | 23 | 24 | 25 |
| 26 | 27 | 28 | 29 | 30 | 31 |  |


Selected Range: None
```tsx
"use client"
import React from "react"import { DateRange } from "react-day-picker"import { Calendar } from "@/components/Calendar"
export const CalendarRangeExample = () => {  const [dateRange, setDateRange] = React.useState<DateRange | undefined>(    undefined,  )  return (    <div className="flex flex-col items-center gap-y-4">      <Calendar        mode="range"        numberOfMonths={2}        selected={dateRange}        onSelect={setDateRange}      />      <p className="rounded-sm bg-gray-100 p-2 text-sm text-gray-500 dark:bg-gray-800 dark:text-gray-300">        Selected Range:{" "}        {dateRange          ? `${dateRange.from?.toLocaleDateString()} – ${dateRange.to?.toLocaleDateString() ?? ""}`          : "None"}      </p>    </div>  )}
```

## [](#example-with-french-locale)Example: With French locale <a id="example-with-french-locale"></a>
Preview
Code
décembre 2025

```mermaid
block-beta
columns 7
  h_0["<b>lu</b>"]
  h_1["<b>ma</b>"]
  h_2["<b>me</b>"]
  h_3["<b>je</b>"]
  h_4["<b>ve</b>"]
  h_5["<b>sa</b>"]
  h_6["<b>di</b>"]
  c_0_0["1"]
  c_0_1["2"]
  c_0_2["3"]
  c_0_3["4"]
  c_0_4["5"]
  c_0_5["6"]
  c_0_6["7"]
  c_1_0["8"]
  c_1_1["9"]
  c_1_2["10"]
  c_1_3["11"]
  c_1_4["12"]
  c_1_5["13"]
  c_1_6["14"]
  c_2_0["15"]
  c_2_1["16"]
  c_2_2["17"]
  c_2_3["18"]
  c_2_4["19"]
  c_2_5["20"]
  c_2_6["21"]
  c_3_0["22"]
  c_3_1["23"]
  c_3_2["24"]
  c_3_3["25"]
  c_3_4["26"]
  c_3_5["27"]
  c_3_6["28"]
  c_4_0["29"]
  c_4_1["30"]
  c_4_2["31"]
  c_4_3["1"]
  c_4_4["2"]
  c_4_5["3"]
  c_4_6["4"]
```

| lu | ma | me | je | ve | sa | di |
|---|---|---|---|---|---|---|
| 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| 8 | 9 | 10 | 11 | 12 | 13 | 14 |
| 15 | 16 | 17 | 18 | 19 | 20 | 21 |
| 22 | 23 | 24 | 25 | 26 | 27 | 28 |
| 29 | 30 | 31 | 1 | 2 | 3 | 4 |


Date sélectionnée: None
```tsx
"use client"
import React from "react"import { fr } from "date-fns/locale"import { Calendar } from "@/components/Calendar"
export const CalendarLocaleExample = () => {  const [date, setDate] = React.useState<Date | undefined>(undefined)  return (    <div className="flex flex-col items-center gap-y-4">      <Calendar locale={fr} selected={date} onSelect={setDate} />      <p className="rounded-sm bg-gray-100 p-2 text-sm text-gray-500 dark:bg-gray-800 dark:text-gray-300">        Date sélectionnée: {date ? date.toLocaleDateString() : "None"}      </p>    </div>  )}
```

## [](#example-with-no-dates-after-today)Example: With no dates after today <a id="example-with-no-dates-after-today"></a>
Preview
Code
December 2025

```mermaid
block-beta
columns 7
  h_0["<b>Mo</b>"]
  h_1["<b>Tu</b>"]
  h_2["<b>We</b>"]
  h_3["<b>Th</b>"]
  h_4["<b>Fr</b>"]
  h_5["<b>Sa</b>"]
  h_6["<b>Su</b>"]
  c_0_0["1"]
  c_0_1["2"]
  c_0_2["3"]
  c_0_3["4"]
  c_0_4["5"]
  c_0_5["6"]
  c_0_6["7"]
  c_1_0["8"]
  c_1_1["9"]
  c_1_2["10"]
  c_1_3["11"]
  c_1_4["12"]
  c_1_5["13"]
  c_1_6["14"]
  c_2_0["15"]
  c_2_1["16"]
  c_2_2["17"]
  c_2_3["18"]
  c_2_4["19"]
  c_2_5["20"]
  c_2_6["21"]
  c_3_0["22"]
  c_3_1["23"]
  c_3_2["24"]
  c_3_3["25"]
  c_3_4["26"]
  c_3_5["27"]
  c_3_6["28"]
  c_4_0["29"]
  c_4_1["30"]
  c_4_2["31"]
  c_4_3["1"]
  c_4_4["2"]
  c_4_5["3"]
  c_4_6["4"]
```

| Mo | Tu | We | Th | Fr | Sa | Su |
|---|---|---|---|---|---|---|
| 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| 8 | 9 | 10 | 11 | 12 | 13 | 14 |
| 15 | 16 | 17 | 18 | 19 | 20 | 21 |
| 22 | 23 | 24 | 25 | 26 | 27 | 28 |
| 29 | 30 | 31 | 1 | 2 | 3 | 4 |


Selected date: None
```tsx
"use client"
import React from "react"import { Calendar } from "@/components/Calendar"
export const CalendarToTodayExample = () => {  const [date, setDate] = React.useState<Date | undefined>(undefined)  return (    <div className="flex flex-col items-center gap-y-4">      <Calendar        enableYearNavigation        toDate={new Date()}        selected={date}        onSelect={setDate}      />      <p className="rounded-sm bg-gray-100 p-2 text-sm text-gray-500 dark:bg-gray-800 dark:text-gray-300">        Selected date: {date ? date.toLocaleDateString() : "None"}      </p>    </div>  )}
```

## [](#api-reference-calendar)API Reference: Calendar <a id="api-reference-calendar"></a>

This component uses the [React Day Picker API](https://react-day-picker.js.org/reference). Note that showWeekNumber and captionLayout are omitted.
"single" | "range"
Default: "single"
Locale
0 | 2 | 1 | 3 | 4 | 5 | 6
Default: 1
number
Default: 1
boolean
Default: false
boolean
Default: false