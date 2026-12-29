
# Choice

Defines a single choice for a multiple-choice question in the assessments section of a tutorial page.
```swift
@Choice(isCorrect: Bool) {
    ...

    @Justification(reaction: String?) { ... }
}
```

## Parameters

A Boolean `true` or `false` value that denotes whether this choice is a correct or incorrect answer. **(required)**
## Overview

Use the `Choice` directive to define a single possible answer for a multiple-choice assessment question in a tutorial. Use the `isCorrect` parameter to denote whether the choice is a correct or incorrect answer. Then, use the [Justification](https://docs.swift.org/latest/documentation/docc/justification) directive to explain why. Optionally, you can display an image for a choice.
```markdown
@Tutorial(time: 30) {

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

            ...

        }
    }
}
```

### Contained Elements

A choice can contain the following items:
[Justification](https://docs.swift.org/latest/documentation/docc/justification)
[Image](https://docs.swift.org/latest/documentation/docc/image)
### Containing Elements

The following items must include a choice:
- [MultipleChoice](https://docs.swift.org/latest/documentation/docc/multiplechoice)

## Related Documentation

- [Assessments](https://docs.swift.org/latest/documentation/docc/assessments)
- [Tutorial](https://docs.swift.org/latest/documentation/docc/tutorial)