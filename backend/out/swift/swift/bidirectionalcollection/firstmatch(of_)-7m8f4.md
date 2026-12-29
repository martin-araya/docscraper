
# firstMatch(of:)

Returns the first match of the specified regex within the collection.
```swift
func firstMatch<Output>(of r: some RegexComponent<Output>) -> Regex<Output>.Match?
```

## Parameters

The regex to search for.
## Return Value

The first match of `regex` in the collection, or `nil` if there isn’t a match.