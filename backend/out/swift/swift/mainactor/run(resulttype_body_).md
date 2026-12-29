
# run(resultType:body:)

Execute the given body closure on the main actor.
```swift
static func run<T>(resultType: T.Type = T.self, body: @MainActor @Sendable () throws -> T) async rethrows -> T where T : Sendable
```