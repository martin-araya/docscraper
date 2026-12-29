
# Resources

Displays a set of links to related resources, like downloads, sample code, and videos.
```swift
@Resources {
    ...
}
```

## Overview

Use the `Resources` directive to include a Resources section at the bottom of a tutorial’s table of contents page. This optional section can offer links to helpful material for continued learning. Provide some text for the top of the section, then add directives, for example [Documentation](https://docs.swift.org/latest/documentation/docc/documentation), [Downloads](https://docs.swift.org/latest/documentation/docc/downloads), [Forums](https://docs.swift.org/latest/documentation/docc/forums), [SampleCode](https://docs.swift.org/latest/documentation/docc/samplecode), and [Videos](https://docs.swift.org/latest/documentation/docc/videos)) for the resource types you want to share.
```markdown
@Tutorials(name: "SlothCreator") {

    ...

    @Resources {
        Explore more resources for learning about sloths.

        @Videos(destination: "https://www.example.com/sloth-videos/") {
            Watch cute videos of sloths climbing, eating, and sleeping.

            - [Treetop Breakfast](https://www.example.com/sloth-videos/breakfast/)
            - [Slow Ascent](https://www.example.com/sloth-videos/climb/)
            - [Rest Time](https://www.example.com/sloth-videos/snoozing/)
        }

        @Downloads(destination: "https://www.example.com/images/sloth-wallpaper/") {
            Download the cutest sloth wallpaper for your iPhone, iPad, or Mac.
        }
    }
}
```

### Contained Elements

A Resources section can contain the following items:
[Documentation](https://docs.swift.org/latest/documentation/docc/documentation)
[Downloads](https://docs.swift.org/latest/documentation/docc/downloads)
[Forums](https://docs.swift.org/latest/documentation/docc/forums)
[SampleCode](https://docs.swift.org/latest/documentation/docc/samplecode)
[Videos](https://docs.swift.org/latest/documentation/docc/videos)
### Containing Elements

The following pages can include a Resources section:
- [Tutorials](https://docs.swift.org/latest/documentation/docc/tutorials)