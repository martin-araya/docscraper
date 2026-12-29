
# init(count:\_:)

Creates a regex component that matches the given component repeated the specified number of times.
```swift
init<W, C1, C2, C3, C4, C5, C6, C7, C8, C9, C10>(count: Int, @RegexComponentBuilder _ componentBuilder: () -> some RegexComponent<(W, C1, C2, C3, C4, C5, C6, C7, C8, C9, C10)>) where Output == (Substring, C1?, C2?, C3?, C4?, C5?, C6?, C7?, C8?, C9?, C10?)
```

## Parameters

The number of times to repeat `component`. `count` must be greater than or equal to zero.
A builder closure that creates the regex component to repeat.