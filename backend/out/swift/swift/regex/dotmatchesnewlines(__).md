
# dotMatchesNewlines(\_:)

Returns a regular expression where the “any” metacharacter (`.`) also matches against the start and end of a line.
```swift
func dotMatchesNewlines(_ dotMatchesNewlines: Bool = true) -> Regex<RegexOutput>
```

## Parameters

A Boolean value indicating whether `.` should match a newline character.
## Return Value

The modified regular expression.