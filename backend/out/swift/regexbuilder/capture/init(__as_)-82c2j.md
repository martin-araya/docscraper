
# init(\_:as:)

Creates a capture for the given component using the specified reference.
```swift
init<W>(_ component: some RegexComponent<W>, as reference: Reference<W>) where Output == (Substring, W)
```

## Parameters

The regex component to capture.
The reference to use for anything captured by `component`.