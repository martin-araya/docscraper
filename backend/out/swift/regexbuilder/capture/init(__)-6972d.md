
# init(\_:)

Creates a capture for the given component.
```swift
init<W, C1, C2, C3, C4>(@RegexComponentBuilder _ componentBuilder: () -> some RegexComponent<(W, C1, C2, C3, C4)>) where Output == (Substring, W, C1, C2, C3, C4)
```

## Parameters

A builder closure that generates a regex component to capture.