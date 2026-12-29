
# init(\_:)

Creates a capture for the given component.
```swift
init<W>(@RegexComponentBuilder _ componentBuilder: () -> some RegexComponent<W>) where Output == (Substring, W)
```

## Parameters

A builder closure that generates a regex component to capture.