
# measure(isolation:\_:)

Inherited from `Clock.measure(isolation:_:)`.
```swift
func measure(isolation: isolated (any Actor)? = #isolation, _ work: () async throws -> Void) async rethrows -> Instant.Duration
```