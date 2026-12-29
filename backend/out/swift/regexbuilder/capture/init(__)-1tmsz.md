
# init(\_:)

Creates a capture for the given component.
```swift
init<W, C1>(_ component: some RegexComponent<(W, C1)>) where Output == (Substring, W, C1)
```

## Parameters

The regex component to capture.