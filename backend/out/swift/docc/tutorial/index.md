
# Tutorial

Displays a tutorial page that teaches your Swift framework or package APIs through interactive coding exercises.
```swift
@Tutorial(time: Int?, projectFiles: ResourceReference?) {
    @Intro(title: String) { ... }
    @Section(...) { ... }
}
```

## Parameters

An integer value that represents the estimated time it takes to complete the tutorial, in minutes. **(optional)**
The name and extension of an archive in your code base, which the reader can download and use or reference while following the tutorial’s steps. **(optional)**
## Requirements

- [Building an Interactive Tutorial](https://docs.swift.org/latest/documentation/docc/building-an-interactive-tutorial)

## Overview

The `Tutorial` directive defines the structure of an individual tutorial page that teaches your Swift framework or package APIs through a series of interactive steps. Your tutorial can include one or more of these individual tutorial pages, and readers navigate to them from a table of contents page—defined by the [Tutorials](https://docs.swift.org/latest/documentation/docc/tutorials) directive.
### Create the Tutorial File

Use a text editor to add a Tutorial file to your documentation catalog and ensure the filename ends in `.tutorial`. Copy and paste the template below into your editor.
```markdown
@Tutorial(time: <#number#>) {
    @Intro(title: "<#text#>") {
        <#text#>

        @Image(source: <#file#>, alt: "<#accessible description#>")
    }

    @Section(title: "<#text#>") {
        @ContentAndMedia {
            <#text#>

            @Image(source: <#file#>, alt: "<#accessible description#>")
        }

        @Steps {
            @Step {
                <#text#>
                @Image(source: <#file#>, alt: "<#accessible description#>")
            }

            @Step {
                <#text#>
                @Code(name: "<#display name#>", file: <#filename.swift#>)
            }
        }
    }
}
```

### Estimate Completion Time

You can give the reader an idea of how long the tutorial page might take to complete by providing an optional estimate in the `time` parameter. Completion time estimates help the reader understand how long they need to set aside to learn your APIs.
```markdown
@Tutorial(time: 30) {

    ...

}
```

When you provide estimates on your individual tutorial pages, the introduction section on the table of contents page automatically calculates and displays a total-completion time estimate for the entire tutorial.
### Provide Source Material

If you need to add downloadable materials, like sample projects and code examples, for your tutorials, archive them and add them to your documentation catalog. Consider offering a base project to which the reader can add code as they work through the steps, as well as a finished project for comparison with their work.
Project files can reside anywhere in your documentation catalog, but it’s good practice to centralize them in a Resources folder. You may want to create a tutorial-specific one if you created a tutorial folder in your documentation catalog.
To share project files with the reader, provide the archive’s name and extension in the `projectFiles` parameter.
```markdown
@Tutorial(time: 30, projectFiles: "SlothCreatorFiles.zip") {

    ...

}
```

### Add an Introduction

A tutorial page begins with an introduction section, defined by an [Intro](https://docs.swift.org/latest/documentation/docc/intro) directive. The introduction is the first thing a reader sees on the page, so it needs to draw them into the content that follows and let them know what to expect. An introduction includes text and an image that serves as the section’s background, or a link to an introduction video.
```markdown
@Tutorial(time: 30) {
    @Intro(title: "Creating and Building a Swift Package") {
        This tutorial guides you through creating and building a Swift Package. Use the package to add your own re-usable classes and structures.

        @Image(source: creating-intro, alt: "An image of the Swift logo.")
    }

    ...

}
```

### Add Sections of Steps

A tutorial page includes sets of steps the reader performs, and those steps are organized into logical sections. For example, a tutorial might include a section of steps that guides a reader through setting up a Swift package, and another section that covers adding a class to that package.
Define sections using the [Section](https://docs.swift.org/latest/documentation/docc/section) directive. You can optionally start with descriptive text and an image or video animation by using the [ContentAndMedia](https://docs.swift.org/latest/documentation/docc/contentandmedia) directive. Once you define a section, you can include steps to perform coding tasks by using the [Steps](https://docs.swift.org/latest/documentation/docc/steps) directive. See the [Code](https://docs.swift.org/latest/documentation/docc/code) directive to learn how to provide code for a step.
```markdown
@Tutorial(time: 30) {
    @Intro(title: "Creating Custom Sloths") {

        ...

    }

    @Section(title: "Create a Swift Package in a new directory") {
        @ContentAndMedia {

            ...

        }

        @Steps {
            @Step {
                Create the directory.

                @Image(source: placeholder-image, alt: "A screenshot showing the command to type in the terminal to create the directory.")
            }

            @Step {
                Create the Swift Package.

                @Image(source: placeholder-image, alt: "A screenshot showing the command to type in the terminal to create the Swift package.")
            }

            @Step {

                ...

            }

            @Step {

                ...

            }
        }
    }

    @Section(title: "Add a customization view") {
        @ContentAndMedia {

            ...

        }

        @Steps {

            ...

        }
    }
}
```

### Check the Reader’s Knowledge

At the end of a tutorial page, you can optionally use an [Assessments](https://docs.swift.org/latest/documentation/docc/assessments) directive to create a section that tests the reader’s knowledge. An assessment section includes a set of multiple-choice questions. If the reader gets a question wrong, you can provide a hint that points them toward the correct answer so they can try again.
```markdown
@Tutorial(time: 30) {
    @Intro(title: "Creating Custom Sloths") {

        ...

    }

    @Section(title: "Create a new project and add SlothCreator") {
        @ContentAndMedia {

            ...

        }

        @Steps {

            ...

        }
    }

    ...

    @Assessments {
        @MultipleChoice {
            What element did you use to add space around and between your views?

            @Choice(isCorrect: false) {
                A state variable.

                @Justification(reaction: "Try again!") {
                    Remember, it's something you used to arrange views vertically.
                }
            }

            @Choice(isCorrect: true) {
                A VStack with trailing padding.

                @Justification(reaction: "That's right!") {
                    A VStack arranges views in a vertical line.
                }
            }

            @Choice(isCorrect: false) {

              ...

            }
        }
    }
}
```

To see the creation of a simple tutorial project from start to finish, see [Building an Interactive Tutorial](https://docs.swift.org/latest/documentation/docc/building-an-interactive-tutorial).
### Contained Elements

A tutorial page can contain the following items:
[Intro](https://docs.swift.org/latest/documentation/docc/intro)
[Section](https://docs.swift.org/latest/documentation/docc/section)
[Assessments](https://docs.swift.org/latest/documentation/docc/assessments)
[Image](https://docs.swift.org/latest/documentation/docc/image)
## Related Documentation

- [Building an Interactive Tutorial](https://docs.swift.org/latest/documentation/docc/building-an-interactive-tutorial)

## Adding Tutorial Pages

- [Article](https://docs.swift.org/latest/documentation/docc/article)