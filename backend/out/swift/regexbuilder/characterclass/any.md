
# any

A character class that matches any element.
```swift
static var any: CharacterClass { get }
```

## Discussion

This character class is unaffected by the `dotMatchesNewlines()` method. To match any character that isn’t a newline, see [anyNonNewline](https://docs.swift.org/latest/documentation/regexbuilder/characterclass/anynonnewline).
This character class is equivalent to the regex syntax “dot” metacharacter in single-line mode: `(?s:.)`.