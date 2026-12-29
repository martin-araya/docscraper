
# measure(\_:)

Measure the elapsed time to execute an asynchronous closure.
```swift
nonisolated(nonsending) func measure(_ work: nonisolated(nonsending)) async rethrows -> Instant.Duration
```

## Discussion

```swift
  let clock = ContinuousClock()
  let elapsed = await clock.measure {
     await someWork()
  }
```