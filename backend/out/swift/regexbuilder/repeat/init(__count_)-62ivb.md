
# init(\_:count:)

Creates a regex component that matches the given component repeated the specified number of times.
```swift
init<W, C1>(_ component: some RegexComponent<(W, C1)>, count: Int) where Output == (Substring, C1?)
```

## Parameters

The regex component to repeat.
The number of times to repeat `component`. `count` must be greater than or equal to zero.