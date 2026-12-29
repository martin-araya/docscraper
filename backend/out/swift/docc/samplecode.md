
# SampleCode

Displays a set of sample code links in the resources section of a tutorial’s table of contents page.
```swift
@SampleCode(...) {
    ...
}
```

## Parameters

A URL to a page of related sample code. **(required)**
## Overview

Use the `SampleCode` directive to add links to related sample code in the Resources section at the bottom of your tutorial’s table of contents page.
DocC renders the URL you specify in the `destination` parameter as a “View more” link at the bottom of the sample code section. Within the directive, add descriptive text and use standard Markdown syntax to provide links to one or more more specific sample code pages. At least one specific sample code link within the directive is required.
```markdown
@Tutorials(name: "SlothCreator") {

    ...

    @Resources {
        Explore more resources for learning about sloths.

        @SampleCode(destination: "https://www.example.com/sloth-code/") {
            Download and explore sample code projects to get to know SlothCreator.

            - [SlothyRoad: Building a Fun, Yet Slow Game](https://www.example.com/sloth-code/slothyroad/)
            - [SpeedySloth: Designing a Faster, More Powerful Sloth](https://www.example.com/sloth-code/speedy/)
            - [SmoothSloth: Adding a Smooth and Glossy Coat to Your Sloth](https://www.example.com/sloth-code/smooth/)
        }
    }
}
```

You can include sample code links alongside other types of resources, like [Documentation](https://docs.swift.org/latest/documentation/docc/documentation),  [Downloads](https://docs.swift.org/latest/documentation/docc/downloads), [Forums](https://docs.swift.org/latest/documentation/docc/forums), and [Videos](https://docs.swift.org/latest/documentation/docc/videos).
### Containing Elements

The following items can contain sample code resources:
- [Resources](https://docs.swift.org/latest/documentation/docc/resources)

## Displaying Resources

- [Documentation](https://docs.swift.org/latest/documentation/docc/documentation)
- [Downloads](https://docs.swift.org/latest/documentation/docc/downloads)
- [Forums](https://docs.swift.org/latest/documentation/docc/forums)
- [Videos](https://docs.swift.org/latest/documentation/docc/videos)