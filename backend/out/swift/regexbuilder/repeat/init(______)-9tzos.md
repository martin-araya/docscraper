
# init(\_:\_:\_:)

Creates a regex component that matches the given component repeated a number of times specified by the given range expression.
```swift
init(_ expression: some RangeExpression<Int>, _ behavior: RegexRepetitionBehavior? = nil, @RegexComponentBuilder _ componentBuilder: () -> some RegexComponent) where Output == Substring
```

## Parameters

A range expression specifying the number of times that `component` can repeat.
The repetition behavior to use when repeating `component` in the match. If `behavior` is `nil`, the default repetition behavior is used, which can be changed from `eager` by calling `repetitionBehavior(_:)` on the resulting `Regex`.
A builder closure that creates the regex component to repeat.