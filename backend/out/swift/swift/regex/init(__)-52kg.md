
# init(\_:)

Creates a regular expression from the given string, using a dynamic capture list.
```swift
init(_ pattern: String) throws
```

## Parameters

A string with regular expression syntax.
## Discussion

Use this initializer to create a `Regex` instance from a regular expression that you have stored in `pattern`.
```swift
let simpleDigits = try Regex("[0-9]+")
```

This initializer throws an error if `pattern` uses invalid regular expression syntax.
The output type of the new `Regex` is the dynamic [AnyRegexOutput](https://docs.swift.org/latest/documentation/swift/anyregexoutput). If you know the capture structure of `pattern` ahead of time, use the `init(_:as:)` initializer instead.