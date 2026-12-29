
# replacing(\_:with:maxReplacements:)

Returns a new collection in which all occurrences of a sequence matching the given regex are replaced by another collection.
```swift
func replacing<Replacement>(_ regex: some RegexComponent, with replacement: Replacement, maxReplacements: Int = .max) -> Self where Replacement : Collection, Replacement.Element == Character
```

## Parameters

A regex describing the sequence to replace.
The new elements to add to the collection.
A number specifying how many occurrences of the sequence matching `regex` to replace. Default is `Int.max`.
## Return Value

A new collection in which all occurrences of subsequence matching `regex` are replaced by `replacement`.