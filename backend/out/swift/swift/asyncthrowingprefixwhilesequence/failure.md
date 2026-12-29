
# AsyncThrowingPrefixWhileSequence.Failure

The type of error produced by this asynchronous sequence.
```swift
typealias Failure = any Error
```

## Discussion

The prefix-while sequence produces errors from either the base sequence or the filtering closure.