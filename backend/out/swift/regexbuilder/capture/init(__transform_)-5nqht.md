
# init(\_:transform:)

Creates a capture for the given component, transforming with the given closure.
```swift
init<W, NewCapture>(@RegexComponentBuilder _ componentBuilder: () -> some RegexComponent<W>, transform: @escaping (W) throws -> NewCapture) where Output == (Substring, NewCapture)
```

## Parameters

A builder closure that generates a regex component to capture.
A closure that takes the substring matched by `component` and returns a new value to capture. If `transform` throws an error, matching is abandoned and the error is returned to the caller.