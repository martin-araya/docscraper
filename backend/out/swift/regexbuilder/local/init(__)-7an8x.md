
# init(\_:)

Creates an atomic group with the given regex component.
```swift
init<W, C1, C2>(@RegexComponentBuilder _ componentBuilder: () -> some RegexComponent<(W, C1, C2)>) where Output == (Substring, C1, C2)
```

## Parameters

A builder closure that generates a regex component to wrap in an atomic group.