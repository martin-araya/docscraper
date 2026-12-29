
# Documentation

Displays a set of documentation links in the resources section of a tutorial’s table of contents page.
```swift
@Documentation(...) {
    ...
}
```

## Parameters

A URL to a page of related documentation. **(required)**
## Overview

Use the `Documentation` directive to add links to related documentation in the Resources section at the bottom of your tutorial’s table of contents page.
DocC renders the URL you specify in the `destination` parameter as a “View more” link at the bottom of the documentation section. Within the directive, add descriptive text and use standard Markdown syntax to provide links to one or more specific documentation pages. At least one specific documentation link within the directive is required.
```markdown
@Tutorials(name: "SlothCreator") {

    ...

    @Resources {
        Explore more resources for learning about sloths.

        @Documentation(destination: "https://www.example.com/sloth-docs/") {
            Browse and search sloth-related documentation.

            - [SlothCreator API](https://www.example.com/sloth-docs/slothcreator/)
            - [Sloth Technical Specification](https://www.example.com/sloth-docs/sloth-spec/)
        }

    }

}
```

You can include documentation alongside other types of resources, like [Downloads](https://docs.swift.org/latest/documentation/docc/downloads),  [Forums](https://docs.swift.org/latest/documentation/docc/forums), [SampleCode](https://docs.swift.org/latest/documentation/docc/samplecode), and [Videos](https://docs.swift.org/latest/documentation/docc/videos).
### Containing Elements

The following items can contain documentation resources:
- [Resources](https://docs.swift.org/latest/documentation/docc/resources)

## Displaying Resources

- [Downloads](https://docs.swift.org/latest/documentation/docc/downloads)
- [Forums](https://docs.swift.org/latest/documentation/docc/forums)
- [SampleCode](https://docs.swift.org/latest/documentation/docc/samplecode)
- [Videos](https://docs.swift.org/latest/documentation/docc/videos)