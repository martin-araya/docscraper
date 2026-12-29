
# init(as:\_:)

Creates a capture for the given component using the specified reference.
```swift
init<W, C1, C2, C3, C4, C5, C6, C7, C8, C9>(as reference: Reference<W>, @RegexComponentBuilder _ componentBuilder: () -> some RegexComponent<(W, C1, C2, C3, C4, C5, C6, C7, C8, C9)>) where Output == (Substring, W, C1, C2, C3, C4, C5, C6, C7, C8, C9)
```

## Parameters

The reference to use for anything captured by `component`.
A builder closure that generates a regex component to capture.