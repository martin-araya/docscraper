
# init(\_:as:)

Creates a capture for the given component using the specified reference.
```swift
init<W, C1, C2, C3, C4, C5>(_ component: some RegexComponent<(W, C1, C2, C3, C4, C5)>, as reference: Reference<W>) where Output == (Substring, W, C1, C2, C3, C4, C5)
```

## Parameters

The regex component to capture.
The reference to use for anything captured by `component`.