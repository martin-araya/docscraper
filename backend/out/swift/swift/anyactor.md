
# AnyActor

Common marker protocol providing a shared “base” for both (local) `Actor` and (potentially remote) `DistributedActor` types.
```swift
typealias AnyActor = AnyObject & Sendable
```

## Discussion

The `AnyActor` marker protocol generalizes over all actor types, including distributed ones. In practice, this protocol can be used to restrict protocols, or generic parameters to only be usable with actors, which provides the guarantee that calls may be safely made on instances of given type without worrying about the thread-safety of it – as they are guaranteed to follow the actor-style isolation semantics.
While both local and distributed actors are conceptually “actors”, there are some important isolation model differences between the two, which make it impossible for one to refine the other.
## Deprecated

- [extractIsolation(\_:)](https://docs.swift.org/latest/documentation/swift/extractisolation(_:))
- [withCheckedContinuation(isolation:function:\_:)](https://docs.swift.org/latest/documentation/swift/withcheckedcontinuation(isolation:function:_:))
- [withCheckedThrowingContinuation(isolation:function:\_:)](https://docs.swift.org/latest/documentation/swift/withcheckedthrowingcontinuation(isolation:function:_:))
- [withUnsafeContinuation(isolation:\_:)](https://docs.swift.org/latest/documentation/swift/withunsafecontinuation(isolation:_:))
- [ConcurrentValue](https://docs.swift.org/latest/documentation/swift/concurrentvalue)
- [Job](https://docs.swift.org/latest/documentation/swift/job)
- [PartialAsyncTask](https://docs.swift.org/latest/documentation/swift/partialasynctask)
- [UnsafeConcurrentValue](https://docs.swift.org/latest/documentation/swift/unsafeconcurrentvalue)
- [UnsafeSendable](https://docs.swift.org/latest/documentation/swift/unsafesendable)
- [UnsafeThrowingContinuation](https://docs.swift.org/latest/documentation/swift/unsafethrowingcontinuation)
- [withUnsafeThrowingContinuation(isolation:\_:)](https://docs.swift.org/latest/documentation/swift/withunsafethrowingcontinuation(isolation:_:))
- [withUnsafeThrowingContinuation(isolation:\_:)](https://docs.swift.org/latest/documentation/swift/withunsafethrowingcontinuation(isolation:_:))