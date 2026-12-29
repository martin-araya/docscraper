
# Chapter

Organizes related tutorial pages into a chapter on a table of contents page.
```swift
@Chapter(name: String) {
    ...

    @Image(source: ResourceReference, alt: String?) { ... }
    @TutorialReference(tutorial: TopicReference)
}
```

## Parameters

The name of the chapter. **(required)**
## Requirements

- [Building an Interactive Tutorial](https://docs.swift.org/latest/documentation/docc/building-an-interactive-tutorial)

## Overview

Chapters appear on a table of contents page and help provide a sense of context and accomplishment as readers move through your tutorial content.
Use `Chapter` directives to organize related tutorial pages into groupings. For each chapter, use the `name` parameter to specify a chapter name, and provide some descriptive text. Then, insert [TutorialReference](https://docs.swift.org/latest/documentation/docc/tutorialreference) directives for the tutorial pages each chapter contains. Optionally, use [Image](https://docs.swift.org/latest/documentation/docc/image) directives to show images that illustrate the chapters’ content.
```markdown
@Tutorials(name: "SlothCreator") {

    ...

    @Chapter(name: "SlothCreator Essentials") {
        @Image(source: chapter1-slothcreatorEssentials, alt: "A wireframe of an app interface that has an outline of a sloth and four buttons below the sloth. The buttons display the following symbols, from left to right: snowflake, fire, wind, and lightning.")

        Create custom sloths and edit their attributes and powers using SlothCreator.

        @TutorialReference(tutorial: "doc:Creating-Custom-Sloths")
    }

    ...

}
```

### Group Related Chapters

If you need a second level of organization on a table of contents page, use [Volume](https://docs.swift.org/latest/documentation/docc/volume) directives to organize related chapters into volume groupings.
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

A chapter can contain the following items:
[Image](https://docs.swift.org/latest/documentation/docc/image)
[TutorialReference](https://docs.swift.org/latest/documentation/docc/tutorialreference)
### Containing Elements

The following items can contain chapters:
- [Tutorials](https://docs.swift.org/latest/documentation/docc/tutorials)
- [Volume](https://docs.swift.org/latest/documentation/docc/volume)

## Organizing Content

- [Volume](https://docs.swift.org/latest/documentation/docc/volume)