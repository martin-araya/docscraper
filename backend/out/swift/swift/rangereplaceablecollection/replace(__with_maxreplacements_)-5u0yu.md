
# replace(\_:with:maxReplacements:)

Replaces all occurrences of a target sequence with a given collection
```swift
mutating func replace<C, Replacement>(_ other: C, with replacement: Replacement, maxReplacements: Int = .max) where C : Collection, Replacement : Collection, Self.Element == C.Element, C.Element == Replacement.Element
```

## Parameters

The sequence to replace.
The new elements to add to the collection.
A number specifying how many occurrences of `other` to replace. Default is `Int.max`.