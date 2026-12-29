
# ContentAndMedia

Displays a grouping that contains text and an image or a video in a section on a tutorial page.
```swift
@ContentAndMedia {
    ...
}
```

## Overview

Use a `ContentAndMedia` directive within a [Section](https://docs.swift.org/latest/documentation/docc/section) or [Stack](https://docs.swift.org/latest/documentation/docc/stack) directive to display a grouping that contains text and an image or a video. Set the `layout` parameter’s value to `"horizontal"`. Then, provide one or more paragraphs of text, followed by an [Image](https://docs.swift.org/latest/documentation/docc/image) or [Video](https://docs.swift.org/latest/documentation/docc/video) directive.
```markdown
@Tutorial(time: 30) {

    ...

    @Section(title: "Add a customization view") {
        @ContentAndMedia {
            Add the ability for users to customize sloths and select their powers.

            @Image(source: 01-creating-section2.png, alt: "An outline of a sloth surrounded by four power type icons. The power type icons are arranged in the following order, clockwise from the top: fire, wind, lightning, and ice.")
        }

        ...

    }
}
```

### Contained Elements

A content and media element must contain one of the following items:
[Image](https://docs.swift.org/latest/documentation/docc/image)
[Video](https://docs.swift.org/latest/documentation/docc/video)
### Containing Elements

The following items can include a content and media element:
- [Section](https://docs.swift.org/latest/documentation/docc/section)
- [Stack](https://docs.swift.org/latest/documentation/docc/stack)

## Customizing Page Layout

- [Stack](https://docs.swift.org/latest/documentation/docc/stack)