
# measure(\_:)

Measure the elapsed time to execute a closure.
```swift
func measure(_ work: () throws -> Void) rethrows -> Instant.Duration
```

## Discussion

```swift
  let clock = ContinuousClock()
  let elapsed = clock.measure {
     someWork()
  }
```