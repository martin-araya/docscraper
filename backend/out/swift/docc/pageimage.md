
# PageImage

Associates an image with a page.
```swift
@PageImage(purpose: Purpose, source: ResourceReference, alt: String?)
```

## Parameters

The image’s purpose. **(required)**
`icon`
`card`
The base file name of an image in your documentation catalog. **(required)**
Alternative text that describes the image to screen readers. **(optional)**
## Requirements

- [Customizing the Appearance of Your Documentation Pages](https://docs.swift.org/latest/documentation/docc/customizing-the-appearance-of-your-documentation-pages)

## Overview

You can use this directive to set the image used when rendering a user-interface element representing the page.
Use the “icon” purpose to customize the icon that DocC uses to represent this page in the navigation sidebar. For article pages, DocC also uses this icon to represent the article in topics sections and in [Links](https://docs.swift.org/latest/documentation/docc/links) directives that use the `list` visual style.
Page images with the “icon” purpose work best when they’re square and when they have good visual clarity at small sizes (less than 20×20 points).
Use the “card” purpose to customize the image that DocC uses to represent this page inside [Links](https://docs.swift.org/latest/documentation/docc/links) directives that use the either the `detailedGrid` or the `compactGrid` visual style. For article pages, DocC also incorporates a partially faded out version of the card image in the background of the page itself.
Page images with the “card” purpose work best when they have a 16:9 aspect ratio. Currently, the largest size that DocC displays a card image is 640×360 points.
If you specify an “icon” page image without specifying a “card” page image, DocC will use the icon as a fallback in places where the card image is preferred. To avoid upscaled pixelated icons in these places, either configure a “card” page image as well or use a scalable vector image asset for the “icon” page image.
## Customizing the Presentation of a Page

- [DisplayName](https://docs.swift.org/latest/documentation/docc/displayname)
- [PageKind](https://docs.swift.org/latest/documentation/docc/pagekind)
- [PageColor](https://docs.swift.org/latest/documentation/docc/pagecolor)
- [CallToAction](https://docs.swift.org/latest/documentation/docc/calltoaction)
- [TitleHeading](https://docs.swift.org/latest/documentation/docc/titleheading)