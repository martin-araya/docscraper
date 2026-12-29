
# init(\_:)

Creates an atomic group with the given regex component.
```swift
init<W, C1>(_ component: some RegexComponent<(W, C1)>) where Output == (Substring, C1)
```

## Parameters

The regex component to wrap in an atomic group.