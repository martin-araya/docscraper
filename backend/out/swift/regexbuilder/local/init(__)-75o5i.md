
# init(\_:)

Creates an atomic group with the given regex component.
```swift
init(@RegexComponentBuilder _ componentBuilder: () -> some RegexComponent) where Output == Substring
```

## Parameters

A builder closure that generates a regex component to wrap in an atomic group.