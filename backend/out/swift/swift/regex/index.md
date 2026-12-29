
# Regex

A regular expression.
```swift
struct Regex<Output>
```

## Overview

Regular expressions are a concise way of describing a pattern, which can help you match or extract portions of a string. You can create a `Regex` instance using regular expression syntax, either in a regex literal or a string.
```swift
// 'keyAndValue' is created using a regex literal
let keyAndValue = /(.+?): (.+)/
// 'simpleDigits' is created from a pattern in a string
let simpleDigits = try Regex("[0-9]+")
```

You can use a `Regex` to search for a pattern in a string or substring. Call `contains(_:)` to check for the presence of a pattern, or `firstMatch(of:)` or `matches(of:)` to find matches.
```swift
let setting = "color: 161 103 230"
if setting.contains(simpleDigits) {
    print("'\(setting)' contains some digits.")
}
// Prints "'color: 161 103 230' contains some digits."
```

When you find a match, the resulting [Regex.Match](https://docs.swift.org/latest/documentation/swift/regex/match) type includes an [output](https://docs.swift.org/latest/documentation/swift/regex/match/output) property that contains the matched substring along with any captures:
```swift
if let match = setting.firstMatch(of: keyAndValue) {
    print("Key: \(match.1)")
    print("Value: \(match.2)")
}
// Key: color
// Value: 161 103 230
```

When you import the `RegexBuilder` module, you can also create `Regex` instances using a clear and flexible declarative syntax. Using this style, you can combine, capture, and transform regexes, `RegexBuilder` types, and custom parsers.
 Prior to Swift 6, you might need to write `#/myregex/#` instead of `/myregex/` when you make a regular expression using a literal. For more information, see [Regular Expression Literals](https://docs.swift.org/swift-book/documentation/the-swift-programming-language/lexicalstructure/#Regular-Expression-Literals) in  *[The Swift Programming Language](https://docs.swift.org/swift-book/)*.
## Conforms To

[RegexComponent](https://docs.swift.org/latest/documentation/swift/regexcomponent)
## Regular Expressions

- [RegexRepetitionBehavior](https://docs.swift.org/latest/documentation/swift/regexrepetitionbehavior)
- [RegexSemanticLevel](https://docs.swift.org/latest/documentation/swift/regexsemanticlevel)
- [RegexWordBoundaryKind](https://docs.swift.org/latest/documentation/swift/regexwordboundarykind)
- [AnyRegexOutput](https://docs.swift.org/latest/documentation/swift/anyregexoutput)
- [RegexComponent](https://docs.swift.org/latest/documentation/swift/regexcomponent)
- [CustomConsumingRegexComponent](https://docs.swift.org/latest/documentation/swift/customconsumingregexcomponent)