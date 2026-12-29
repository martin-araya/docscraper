
# init(\_:)

Creates a capture for the given component.
```swift
init<W>(_ component: some RegexComponent<W>) where Output == (Substring, W)
```

## Parameters

The regex component to capture.