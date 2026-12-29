
# continuous

A clock that measures time that always increments but does not stop incrementing while the system is asleep.
```swift
static var continuous: ContinuousClock { get }
```

## Discussion

```swift
  try await Task.sleep(until: .now + .seconds(3), clock: .continuous)
```