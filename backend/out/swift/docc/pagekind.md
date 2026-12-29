
# PageKind

A directive that allows you to set a page’s kind, which affects its default title heading and page icon.
```swift
@PageKind(_ kind: Kind)
```

## Parameters

The page kind to apply to the page. **(required)**
`article`
`sampleCode`
## Overview

The `@PageKind` directive tells Swift-DocC to treat a documentation page as a particular “kind”. This is used to determine the page’s default navigator icon, as well as the default title heading on the page itself.
The available page kinds are `article` and `sampleCode`.
This directive is only valid within a `@Metadata` directive:
```markdown
@Metadata {
    @PageKind(sampleCode)
}
```

## Customizing the Presentation of a Page

- [DisplayName](https://docs.swift.org/latest/documentation/docc/displayname)
- [PageImage](https://docs.swift.org/latest/documentation/docc/pageimage)
- [PageColor](https://docs.swift.org/latest/documentation/docc/pagecolor)
- [CallToAction](https://docs.swift.org/latest/documentation/docc/calltoaction)
- [TitleHeading](https://docs.swift.org/latest/documentation/docc/titleheading)