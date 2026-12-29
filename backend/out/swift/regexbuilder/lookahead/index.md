
# Lookahead

A regex component that allows a match to continue only if its contents match at the given location.
```swift
struct Lookahead<Output>
```

## Overview

A lookahead is a zero-length assertion that its included regex matches at a particular position. Lookaheads do not advance the overall matching position in the input string — once a lookahead succeeds, matching continues in the regex from the same position.
## Conforms To

[RegexComponent](https://docs.swift.org/latest/documentation/swift/regexcomponent)
## Components

- [RegexComponent](https://docs.swift.org/latest/documentation/swift/regexcomponent)
- [CharacterClass](https://docs.swift.org/latest/documentation/regexbuilder/characterclass)
- [Anchor](https://docs.swift.org/latest/documentation/regexbuilder/anchor)
- [NegativeLookahead](https://docs.swift.org/latest/documentation/regexbuilder/negativelookahead)
- [ChoiceOf](https://docs.swift.org/latest/documentation/regexbuilder/choiceof)