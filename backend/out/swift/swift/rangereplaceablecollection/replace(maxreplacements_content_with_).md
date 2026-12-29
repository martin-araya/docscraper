
# replace(maxReplacements:content:with:)

Replaces all matches for the regex in this collection, using the given closures to create the replacement and the regex.
```swift
mutating func replace<Output, Replacement>(maxReplacements: Int = .max, @RegexComponentBuilder content: () -> some RegexComponent<Output>, with replacement: (Regex<Output>.Match) throws -> Replacement) rethrows where Replacement : Collection, Replacement.Element == Character
```

## Parameters

A number specifying how many occurrences of the regex to replace, using `content` to create the regex.
A closure that returns the collection to search for and replace.
A closure that receives the full match information, including captures, and returns a replacement collection.