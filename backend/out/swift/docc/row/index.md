
# Row

A container directive that arranges content into a grid-based row and column layout.
```swift
@Row(numberOfColumns: Int?) {
    @Column(size: Int = 1) { ... }
}
```

## Parameters

The number of columns available in this row. **(optional)**
## Overview

Create a new row by creating an `@Row` that contains child `@Column` directives.
```md
@Row {
   @Column {
      @Image(source: "icon-power-icon", alt: "A blue square containing a snowflake.") {
         Ice power
      }
   }

   @Column {
      @Image(source: "fire-power-icon", alt: "A red square containing a flame.") {
         Fire power
      }
   }

   @Column {
      @Image(source: "wind-power-icon", alt: "A teal square containing a breath of air.") {
         Wind power
      }
   }

   @Column {
      @Image(source: "lightning-power-icon", alt: "A yellow square containing a lightning bolt.") {
         Lightning power
      }
   }
}
```

## Creating Custom Page Layouts

- [TabNavigator](https://docs.swift.org/latest/documentation/docc/tabnavigator)
- [Links](https://docs.swift.org/latest/documentation/docc/links)
- [Small](https://docs.swift.org/latest/documentation/docc/small)