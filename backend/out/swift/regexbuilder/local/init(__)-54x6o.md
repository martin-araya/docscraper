
# init(\_:)

Creates an atomic group with the given regex component.
```swift
init<W, C1, C2, C3, C4, C5, C6, C7>(@RegexComponentBuilder _ componentBuilder: () -> some RegexComponent<(W, C1, C2, C3, C4, C5, C6, C7)>) where Output == (Substring, C1, C2, C3, C4, C5, C6, C7)
```

## Parameters

A builder closure that generates a regex component to wrap in an atomic group.