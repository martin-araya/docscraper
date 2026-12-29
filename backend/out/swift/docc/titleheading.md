
# TitleHeading

A directive that specifies a title heading for a given documentation page.
```swift
@TitleHeading(_ heading: String)
```

## Parameters

The text for the custom title heading.
## Overview

Place the `TitleHeading` directive within a `Metadata` directive to configure a documentation page to show a custom title heading. Custom title headings, along with custom [PageImage](https://docs.swift.org/latest/documentation/docc/pageimage) and [PageColor](https://docs.swift.org/latest/documentation/docc/pagecolor), allow for the creation of custom kinds of pages beyond just articles.
A title heading is also known as a page eyebrow or kicker.
```markdown
# ``SlothCreator``

@Metadata {
    @TitleHeading("Release Notes")
}
```

A custom title heading appears in place of the page kind at the top of the page.
### Containing Elements

The following items can include a title heading element:
## Customizing the Presentation of a Page

- [DisplayName](https://docs.swift.org/latest/documentation/docc/displayname)
- [PageImage](https://docs.swift.org/latest/documentation/docc/pageimage)
- [PageKind](https://docs.swift.org/latest/documentation/docc/pagekind)
- [PageColor](https://docs.swift.org/latest/documentation/docc/pagecolor)
- [CallToAction](https://docs.swift.org/latest/documentation/docc/calltoaction)