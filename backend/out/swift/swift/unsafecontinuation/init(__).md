
# init(\_:)

Convert a non-copyable continuation to an [UnsafeContinuation](https://docs.swift.org/latest/documentation/swift/unsafecontinuation).
```swift
init(_ continuation: consuming Continuation<T, E>)
```

## Discussion

An unsafe continuation may be escaped into contexts where the non-copyable semantics would not be able to statically enforce the resume-once semantics, however the correct use of the continuation is enforced in some way at runtime.