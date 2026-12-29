
# init(\_:)

Creates a capture for the given component.
```swift
init<W, C1, C2>(@RegexComponentBuilder _ componentBuilder: () -> some RegexComponent<(W, C1, C2)>) where Output == (Substring, W, C1, C2)
```

## Parameters

A builder closure that generates a regex component to capture.