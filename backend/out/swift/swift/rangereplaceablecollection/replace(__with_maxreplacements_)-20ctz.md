
# replace(\_:with:maxReplacements:)

Replaces all occurrences of the sequence matching the given regex with a given collection.
```swift
mutating func replace<Replacement>(_ regex: some RegexComponent, with replacement: Replacement, maxReplacements: Int = .max) where Replacement : Collection, Replacement.Element == Character
```

## Parameters

A regex describing the sequence to replace.
The new elements to add to the collection.
A number specifying how many occurrences of the sequence matching `regex` to replace. Default is `Int.max`.