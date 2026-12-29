
# init(\_:)

Creates a capture for the given component.
```swift
init<W, C1, C2, C3, C4, C5, C6, C7, C8, C9, C10>(@RegexComponentBuilder _ componentBuilder: () -> some RegexComponent<(W, C1, C2, C3, C4, C5, C6, C7, C8, C9, C10)>) where Output == (Substring, W, C1, C2, C3, C4, C5, C6, C7, C8, C9, C10)
```

## Parameters

A builder closure that generates a regex component to capture.