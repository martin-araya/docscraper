
# init(\_:)

Automatically opt-in to complex equality semantics if the Executor implements `Equatable`.
```swift
init<E>(_ executor: E) where E : SerialExecutor
```