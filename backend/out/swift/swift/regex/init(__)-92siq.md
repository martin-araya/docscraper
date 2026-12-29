
# init(\_:)

Creates a regular expression with a dynamic capture list from the given regular expression.
```swift
init<OtherOutput>(_ regex: Regex<OtherOutput>)
```

## Parameters

A regular expression to convert to use a dynamic capture list.
## Discussion

You can use this initializer to convert a `Regex` with strongly-typed captures into a `Regex` with `AnyRegexOutput` as its output type.