
# init(\_:count:)

Creates a regex component that matches the given component repeated the specified number of times.
```swift
init(_ component: some RegexComponent, count: Int) where Output == Substring
```

## Parameters

The regex component to repeat.
The number of times to repeat `component`. `count` must be greater than or equal to zero.