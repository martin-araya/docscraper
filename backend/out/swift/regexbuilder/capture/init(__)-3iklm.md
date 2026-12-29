
# init(\_:)

Creates a capture for the given component.
```swift
init<W, C1, C2, C3, C4, C5>(_ component: some RegexComponent<(W, C1, C2, C3, C4, C5)>) where Output == (Substring, W, C1, C2, C3, C4, C5)
```

## Parameters

The regex component to capture.