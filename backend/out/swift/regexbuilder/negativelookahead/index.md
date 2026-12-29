
# NegativeLookahead

A regex component that allows a match to continue only if its contents do not match at the given location.
```swift
struct NegativeLookahead<Output>
```

## Overview

A negative lookahead is a zero-length assertion that its included regex does not match at a particular position. Lookaheads do not advance the overall matching position in the input string — once a lookahead succeeds, matching continues in the regex from the same position.
## Conforms To

[RegexComponent](https://docs.swift.org/latest/documentation/swift/regexcomponent)
## Components

- [RegexComponent](https://docs.swift.org/latest/documentation/swift/regexcomponent)
- [CharacterClass](https://docs.swift.org/latest/documentation/regexbuilder/characterclass)
- [Anchor](https://docs.swift.org/latest/documentation/regexbuilder/anchor)
- [Lookahead](https://docs.swift.org/latest/documentation/regexbuilder/lookahead)
- [ChoiceOf](https://docs.swift.org/latest/documentation/regexbuilder/choiceof)