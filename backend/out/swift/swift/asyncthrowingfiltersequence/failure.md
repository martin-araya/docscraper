
# AsyncThrowingFilterSequence.Failure

The type of element produced by this asynchronous sequence.
```swift
typealias Failure = any Error
```

## Discussion

The filter sequence produces errors from either the base sequence or the filtering closure.