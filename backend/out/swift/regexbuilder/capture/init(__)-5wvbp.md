
# init(\_:)

Creates a capture for the given component.
```swift
init<W, C1, C2>(_ component: some RegexComponent<(W, C1, C2)>) where Output == (Substring, W, C1, C2)
```

## Parameters

The regex component to capture.