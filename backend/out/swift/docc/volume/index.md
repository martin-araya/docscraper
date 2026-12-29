
# Volume

Organizes related chapters into a volume on a tutorial’s table of contents page.
```swift
@Volume(...) {
    ...
}
```

## Parameters

The name of the volume. **(required)**
## Overview

If you need a second level of organization on a table of contents page, use `Volume` directives to organize related chapters into volume groupings. For each volume, use the `name` parameter to specify a volume name, and provide some descriptive text. Then, insert [Chapter](https://docs.swift.org/latest/documentation/docc/chapter) directives for the chapters each volume contains. Optionally, use an [Image](https://docs.swift.org/latest/documentation/docc/image) directive to show an image for a volume.
```markdown
@Tutorials(name: "SlothCreator") {
    @Intro(title: "Meet SlothCreator") {

        ...
    }

    @Volume(name: "Getting Started") {
        Building sloths, caring for them, and interacting with them.

        @Chapter(name: "SlothCreator Essentials") {
            ...
        }

        @Chapter(name: "Basic Sloth Care") {
            ...
        }

        @Chapter(name: "Basic Sloth Interaction") {
            ...
        }
    }

    @Volume(name: "Climbing Higher") {
        Taking your sloths to the next level.

        @Chapter(name: "Powering Up") {
            ...
        }

        ...
    }

   ...
}
```

### Contained Elements

A volume can contain the following items:
[Chapter](https://docs.swift.org/latest/documentation/docc/chapter)
[Image](https://docs.swift.org/latest/documentation/docc/image)
### Containing Elements

The following pages can include volumes:
- [Tutorials](https://docs.swift.org/latest/documentation/docc/tutorials)

## Organizing Content

- [Chapter](https://docs.swift.org/latest/documentation/docc/chapter)