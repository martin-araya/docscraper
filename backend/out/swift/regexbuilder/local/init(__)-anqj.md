
# init(\_:)

Creates an atomic group with the given regex component.
```swift
init<W, C1, C2, C3, C4, C5, C6, C7, C8, C9, C10>(_ component: some RegexComponent<(W, C1, C2, C3, C4, C5, C6, C7, C8, C9, C10)>) where Output == (Substring, C1, C2, C3, C4, C5, C6, C7, C8, C9, C10)
```

## Parameters

The regex component to wrap in an atomic group.