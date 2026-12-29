
# ChoiceOf

A regex component that chooses exactly one of its constituent regex components when matching.
```swift
struct ChoiceOf<Output>
```

## Overview

You can use `ChoiceOf` to provide a group of regex components, each of which can be exclusively matched. In this example, `regex` successfully matches either a `"CREDIT"` or `"DEBIT"` substring:
```swift
let regex = Regex {
    ChoiceOf {
        "CREDIT"
        "DEBIT"
    }
}
let match = try regex.prefixMatch(in: "DEBIT    04032020    Payroll $69.73")
print(match?.0 as Any)
// Prints "DEBIT"
```

## Conforms To

[RegexComponent](https://docs.swift.org/latest/documentation/swift/regexcomponent)
## Components

- [RegexComponent](https://docs.swift.org/latest/documentation/swift/regexcomponent)
- [CharacterClass](https://docs.swift.org/latest/documentation/regexbuilder/characterclass)
- [Anchor](https://docs.swift.org/latest/documentation/regexbuilder/anchor)
- [Lookahead](https://docs.swift.org/latest/documentation/regexbuilder/lookahead)
- [NegativeLookahead](https://docs.swift.org/latest/documentation/regexbuilder/negativelookahead)