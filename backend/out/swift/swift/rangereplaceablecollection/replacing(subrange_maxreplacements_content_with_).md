
# replacing(subrange:maxReplacements:content:with:)

Returns a new collection in which all matches for the regex are replaced, using the given closures to create the replacement and the regex.
```swift
func replacing<Output, Replacement>(subrange: Range<Index>, maxReplacements: Int = .max, @RegexComponentBuilder content: () -> some RegexComponent<Output>, with replacement: (Regex<Output>.Match) throws -> Replacement) rethrows -> Self where Replacement : Collection, Replacement.Element == Character
```

## Parameters

The range in the collection in which to search for the regex, using `content` to create the regex.
A number specifying how many occurrences of the regex to replace.
A closure that returns the collection to search for and replace.
A closure that receives the full match information, including captures, and returns a replacement collection.
## Return Value

A new collection in which all matches for regex in `subrange` are replaced by the result of calling `replacement`, where regex is the result of calling `content`.