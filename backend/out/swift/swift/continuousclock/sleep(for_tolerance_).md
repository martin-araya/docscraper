
# sleep(for:tolerance:)

Suspends for the given duration.
```swift
func sleep(for duration: Instant.Duration, tolerance: Instant.Duration? = nil) async throws
```

## Discussion

Prefer to use the `sleep(until:tolerance:)` method on `Clock` if you have access to an absolute instant.