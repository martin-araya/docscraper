
# unicodeScalar

Match at the Unicode scalar level.
```swift
static var unicodeScalar: RegexSemanticLevel { get }
```

## Discussion

At this semantic level, the string’s `UnicodeScalarView` is used for matching, and each matched element is a `UnicodeScalar` value.