
# Links

A directive for authoring authoring embedded previews of documentation links (similar to how links are currently rendered in Topics sections) anywhere on the page without affecting page curation behavior.
```swift
@Links(visualStyle: VisualStyle) {
    ...
}
```

## Parameters

The specified style that should be used when rendering the specified links. **(required)**
`list`
`compactGrid`
`detailedGrid`
## Overview

`@Links` gives authors flexibility in choosing how they want to highlight documentation on the page itself versus in the navigation sidebar. It also allows for mixing and matching different visual styles of topics.
```md
...

### What's New in SlothCreator

@Links(visualStyle: compactGrid) {
   - <doc:get-started-preparing-sloth-food>
   - <doc:feeding-your-sloth-in-winter>
   - <doc:ordering-food-delivery>
}

...
```

## Creating Custom Page Layouts

- [Row](https://docs.swift.org/latest/documentation/docc/row)
- [TabNavigator](https://docs.swift.org/latest/documentation/docc/tabnavigator)
- [Small](https://docs.swift.org/latest/documentation/docc/small)