
# matches(of:)

Returns a collection containing all matches of the specified regex.
```swift
func matches<Output>(of r: some RegexComponent<Output>) -> [Regex<Output>.Match]
```

## Parameters

The regex to search for.
## Return Value

A collection of matches of `regex`.