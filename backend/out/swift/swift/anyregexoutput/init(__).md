
# init(\_:)

Creates a dynamic regular expression match output from an existing match.
```swift
init<Output>(_ match: Regex<Output>.Match)
```

## Discussion

You can use this initializer when you need an `AnyRegexOutput` instance instead of the output type of a strongly-typed `Regex.Match`.