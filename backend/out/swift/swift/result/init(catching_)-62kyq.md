
# init(catching:)

Creates a new result by evaluating a throwing closure, capturing the returned value as a success, or any thrown error as a failure.
```swift
init(catching body: () throws(Failure) -> Success)
```

## Parameters

A potentially throwing closure to evaluate.