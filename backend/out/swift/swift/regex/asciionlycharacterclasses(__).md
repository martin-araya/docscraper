
# asciiOnlyCharacterClasses(\_:)

Returns a regular expression that matches only ASCII characters when matching character classes.
```swift
func asciiOnlyCharacterClasses(_ useASCII: Bool = true) -> Regex<RegexOutput>
```

## Parameters

A Boolean value indicating whether to match only ASCII characters when matching character classes.
## Return Value

The modified regular expression.