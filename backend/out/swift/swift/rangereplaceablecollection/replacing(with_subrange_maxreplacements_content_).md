
# replacing(with:subrange:maxReplacements:content:)

Returns a new collection in which all matches for the regex are replaced, using the given closure to create the regex.
```swift
func replacing<Replacement>(with replacement: Replacement, subrange: Range<Index>, maxReplacements: Int = .max, @RegexComponentBuilder content: () -> some RegexComponent) -> Self where Replacement : Collection, Replacement.Element == Character
```

## Parameters

The new elements to add to the collection in place of each match for the regex, using `content` to create the regex.
The range in the collection in which to search for the regex.
A number specifying how many occurrences of the regex to replace.
A closure that returns the collection to search for and replace.
## Return Value

A new collection in which all matches for regex in `subrange` are replaced by `replacement`, using `content` to create the regex.