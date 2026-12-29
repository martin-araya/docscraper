
# Intro

Displays an introduction section at the top of a table of contents or tutorial page.
```swift
@Intro(title: String) {
    ...
}
```

## Parameters

A title to show at the top of the introduction. **(required)**
## Requirements

- [Building an Interactive Tutorial](https://docs.swift.org/latest/documentation/docc/building-an-interactive-tutorial)

## Overview

You can display an introduction at the top of every table of contents by using the [Tutorials](https://docs.swift.org/latest/documentation/docc/tutorials) directive and at the top of every tutorial page by using the [Tutorial](https://docs.swift.org/latest/documentation/docc/tutorial) directive. It’s the first thing a reader sees on these pages, so it needs to draw them into the content that follows.
Example of an introduction section on a table of contents page:
Example of an introduction section on a tutorial page:
Use the `Intro` directive to insert an introduction section. In the `title` parameter, specify a title to show at the top of the introduction. Next, provide some engaging text. Finally, add an `Image` to serve as the section’s background, or a `Video` directive to display a link to an introduction video. See [Image](https://docs.swift.org/latest/documentation/docc/image) and [Video](https://docs.swift.org/latest/documentation/docc/video) for supported media file formats and naming conventions.
```markdown
@Tutorials(name: "SlothCreator") {
    @Intro(title: "Meet SlothCreator") {
        Create, catalog, and care for sloths using SlothCreator.
        Get started with SlothCreator by building the demo app _Slothy_.

        @Image(source: slothcreator-intro.png, alt: "An illustration of 3 iPhones in portrait mode, displaying the UI of finding, creating, and taking care of a sloth in Slothy — the sample app that you build in this collection of tutorials.")
    }

    ...

}
```

DocC automatically adds additional elements to introduction sections during rendering. For example, on a table of contents page, the introduction calculates and displays the total estimated time to complete all pages of the tutorial. It derives this value by combining the time estimates you provide on individual tutorial pages. The table of contents introduction also includes a Get Started button that takes readers to the first tutorial page.
### Contained Elements

An introduction can contain the following items:
[Image](https://docs.swift.org/latest/documentation/docc/image)
[Video](https://docs.swift.org/latest/documentation/docc/video)
### Containing Elements

The following pages must include an introduction section:
- [Tutorial](https://docs.swift.org/latest/documentation/docc/tutorial)
- [Tutorials](https://docs.swift.org/latest/documentation/docc/tutorials)