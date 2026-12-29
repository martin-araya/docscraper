
# init(as:\_:)

Creates a capture for the given component using the specified reference.
```swift
init<W>(as reference: Reference<W>, @RegexComponentBuilder _ componentBuilder: () -> some RegexComponent<W>) where Output == (Substring, W)
```

## Parameters

The reference to use for anything captured by `component`.
A builder closure that generates a regex component to capture.