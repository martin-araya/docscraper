
# CallToAction

A directive that adds a prominent button or link to a page’s header.
```swift
@CallToAction(url: URL?, file: ResourceReference?, purpose: Purpose?, label: String?)
```

## Parameters

The location of the associated link, as a fixed URL. **(optional)**
The location of the associated link, as a reference to a file in this documentation bundle. **(optional)**
The purpose of this Call to Action, which provides a default button label. **(optional)**
`download`
`link`
Text to use as the button label, which may override the default provided by a given `purpose`. **(optional)**
## Overview

A “Call to Action” has two main components: a link or file path, and the link text to display.
The link path can be specified in one of two ways:
- The `url` parameter specifies a URL that will be used verbatim. Use this when you’re linking to an external page or externally-hosted file.
- The `path` parameter specifies the path to a file hosted within your documentation catalog. Use this if you’re linking to a downloadable file that you’re managing alongside your articles and tutorials.

The link text can also be specified in one of two ways:
- The `purpose` parameter can be used to use a default button label. There are two valid values:

  - `download` indicates that the link is to a downloadable file. The button will be labeled “Download”.
  - `link` indicates that the link is to an external webpage.
The button will be labeled “Visit” when used on article pages and “View Source” when used on sample code pages.
- The `label` parameter specifies the literal text to use as the button label.

`@CallToAction` requires one of `url` or `path`, and one of `purpose` or `label`. Specifying both `purpose` and `label` is allowed, but the `label` will override the default label provided by `purpose`.
This directive is only valid within a [Metadata](https://docs.swift.org/latest/documentation/docc/metadata) directive:
```markdown
@Metadata {
    @CallToAction(url: "https://example.com/sample.zip", purpose: download)
}
```

## Customizing the Presentation of a Page

- [DisplayName](https://docs.swift.org/latest/documentation/docc/displayname)
- [PageImage](https://docs.swift.org/latest/documentation/docc/pageimage)
- [PageKind](https://docs.swift.org/latest/documentation/docc/pagekind)
- [PageColor](https://docs.swift.org/latest/documentation/docc/pagecolor)
- [TitleHeading](https://docs.swift.org/latest/documentation/docc/titleheading)