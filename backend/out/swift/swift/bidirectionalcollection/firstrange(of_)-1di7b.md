
# firstRange(of:)

Finds and returns the range of the first occurrence of a given regex within the collection.
```swift
func firstRange(of regex: some RegexComponent) -> Range<Index>?
```

## Parameters

The regex to search for.
## Return Value

A range in the collection of the first occurrence of `regex`. Returns `nil` if `regex` is not found.