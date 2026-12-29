
# init(\_:\_:)

Creates a regex component that matches the given component zero or more times.
```swift
init(_ component: some RegexComponent, _ behavior: RegexRepetitionBehavior? = nil) where Output == Substring
```

## Parameters

The regex component.
The repetition behavior to use when repeating `component` in the match. If `behavior` is `nil`, the default repetition behavior is used, which can be changed from `eager` by calling `repetitionBehavior(_:)` on the resulting `Regex`.