
# PageColor

A directive that specifies an accent color for a given documentation page.
```swift
@PageColor(_ color: Color)
```

## Parameters

A context-dependent, standard color. **(required)**
`blue`
`gray`
`green`
`orange`
`purple`
`red`
`yellow`
## Requirements

- [Customizing the Appearance of Your Documentation Pages](https://docs.swift.org/latest/documentation/docc/customizing-the-appearance-of-your-documentation-pages)

## Overview

Use the `PageColor` directive to provide a hint to the renderer as to how the page should be accented with color. The renderer may use this color, depending on the context, as a foundation for other colors used on the page. For example, Swift-DocC-Render uses this color as the primary background color of a page’s introduction section and adjusts other elements in the introduction section to account for the new background.
This directive is only valid within a [Metadata](https://docs.swift.org/latest/documentation/docc/metadata) directive:
```markdown
@Metadata {
    @PageColor(orange)
}
```

## Customizing the Presentation of a Page

- [DisplayName](https://docs.swift.org/latest/documentation/docc/displayname)
- [PageImage](https://docs.swift.org/latest/documentation/docc/pageimage)
- [PageKind](https://docs.swift.org/latest/documentation/docc/pagekind)
- [CallToAction](https://docs.swift.org/latest/documentation/docc/calltoaction)
- [TitleHeading](https://docs.swift.org/latest/documentation/docc/titleheading)