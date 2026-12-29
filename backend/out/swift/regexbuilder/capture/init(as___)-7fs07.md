
# init(as:\_:)

Creates a capture for the given component using the specified reference.
```swift
init<W, C1, C2, C3>(as reference: Reference<W>, @RegexComponentBuilder _ componentBuilder: () -> some RegexComponent<(W, C1, C2, C3)>) where Output == (Substring, W, C1, C2, C3)
```

## Parameters

The reference to use for anything captured by `component`.
A builder closure that generates a regex component to capture.