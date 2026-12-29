
# replace(\_:maxReplacements:with:)

Replaces all occurrences of the sequence matching the given regex with a given collection.
```swift
mutating func replace<Output, Replacement>(_ regex: some RegexComponent<Output>, maxReplacements: Int = .max, with replacement: (Regex<Output>.Match) throws -> Replacement) rethrows where Replacement : Collection, Replacement.Element == Character
```

## Parameters

A regex describing the sequence to replace.
A number specifying how many occurrences of the sequence matching `regex` to replace. Default is `Int.max`.
A closure that receives the full match information, including captures, and returns a replacement collection.