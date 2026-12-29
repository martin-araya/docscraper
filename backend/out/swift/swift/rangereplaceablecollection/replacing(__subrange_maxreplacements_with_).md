
# replacing(\_:subrange:maxReplacements:with:)

Returns a new collection in which all occurrences of a sequence matching the given regex are replaced by another regex match.
```swift
func replacing<Output, Replacement>(_ regex: some RegexComponent<Output>, subrange: Range<Index>, maxReplacements: Int = .max, with replacement: (Regex<Output>.Match) throws -> Replacement) rethrows -> Self where Replacement : Collection, Replacement.Element == Character
```

## Parameters

A regex describing the sequence to replace.
The range in the collection in which to search for `regex`.
A number specifying how many occurrences of the sequence matching `regex` to replace. Default is `Int.max`.
A closure that receives the full match information, including captures, and returns a replacement collection.
## Return Value

A new collection in which all occurrences of subsequence matching `regex` are replaced by `replacement`.