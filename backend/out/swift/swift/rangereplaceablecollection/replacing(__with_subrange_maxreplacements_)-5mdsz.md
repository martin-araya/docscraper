
# replacing(\_:with:subrange:maxReplacements:)

Returns a new collection in which all occurrences of a sequence matching the given regex are replaced by another collection.
```swift
func replacing<Replacement>(_ regex: some RegexComponent, with replacement: Replacement, subrange: Range<Index>, maxReplacements: Int = .max) -> Self where Replacement : Collection, Replacement.Element == Character
```

## Parameters

A regex describing the sequence to replace.
The new elements to add to the collection.
The range in the collection in which to search for `regex`.
A number specifying how many occurrences of the sequence matching `regex` to replace. Default is `Int.max`.
## Return Value

A new collection in which all occurrences of subsequence matching `regex` in `subrange` are replaced by `replacement`.