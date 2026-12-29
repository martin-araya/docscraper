
# wholeMatch(of:)

Matches a regex in its entirety, where the regex is created by the given closure.
```swift
func wholeMatch<Output>(@RegexComponentBuilder of content: () -> some RegexComponent<Output>) -> Regex<Output>.Match?
```

## Parameters

A closure that returns a regex to match against.
## Return Value

The match if there is one, or `nil` if none.