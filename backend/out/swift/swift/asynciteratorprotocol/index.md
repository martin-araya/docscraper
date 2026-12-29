
# AsyncIteratorProtocol

A type that asynchronously supplies the values of a sequence one at a time.
```swift
protocol AsyncIteratorProtocol<Element, Failure>
```

## Overview

The `AsyncIteratorProtocol` defines the type returned by the `makeAsyncIterator()` method of the `AsyncSequence` protocol. In short, the iterator is what produces the asynchronous sequence’s values. The protocol defines a single asynchronous method, `next()`, which either produces the next element of the sequence, or returns `nil` to signal the end of the sequence.
To implement your own `AsyncSequence`, implement a wrapped type that conforms to `AsyncIteratorProtocol`. The following example shows a `Counter` type that uses an inner iterator to monotonically generate `Int` values until reaching a `howHigh` value. While this example isn’t itself asynchronous, it shows the shape of a custom sequence and iterator, and how to use it as if it were asynchronous:
```swift
struct Counter: AsyncSequence {
    typealias Element = Int
    let howHigh: Int

    struct AsyncIterator: AsyncIteratorProtocol {
        let howHigh: Int
        var current = 1

        mutating func next() async -> Int? {
            // A genuinely asynchronous implementation uses the `Task`
            // API to check for cancellation here and return early.
            guard current <= howHigh else {
                return nil
            }

            let result = current
            current += 1
            return result
        }
    }

    func makeAsyncIterator() -> AsyncIterator {
        return AsyncIterator(howHigh: howHigh)
    }
}
```

At the call site, this looks like:
```swift
for await number in Counter(howHigh: 10) {
  print(number, terminator: " ")
}
// Prints "1 2 3 4 5 6 7 8 9 10 "
```

### End of Iteration

The iterator returns `nil` to indicate the end of the sequence. After returning `nil` (or throwing an error) from `next()`, the iterator enters a terminal state, and all future calls to `next()` must return `nil`.
### Cancellation

Types conforming to `AsyncIteratorProtocol` should use the cancellation primitives provided by Swift’s `Task` API. The iterator can choose how to handle and respond to cancellation, including:
- Checking the `isCancelled` value of the current `Task` inside `next()` and returning `nil` to terminate the sequence.
- Calling `checkCancellation()` on the `Task`, which throws a `CancellationError`.
- Implementing `next()` with a `withTaskCancellationHandler(handler:operation:)` invocation to immediately react to cancellation.

If the iterator needs to clean up on cancellation, it can do so after checking for cancellation as described above, or in `deinit` if it’s a reference type.
## Conforming Types

[AsyncCompactMapSequence.Iterator](https://docs.swift.org/latest/documentation/swift/asynccompactmapsequence/iterator) · [AsyncDropFirstSequence.Iterator](https://docs.swift.org/latest/documentation/swift/asyncdropfirstsequence/iterator) · [AsyncDropWhileSequence.Iterator](https://docs.swift.org/latest/documentation/swift/asyncdropwhilesequence/iterator) · [AsyncFilterSequence.Iterator](https://docs.swift.org/latest/documentation/swift/asyncfiltersequence/iterator) · [AsyncFlatMapSequence.Iterator](https://docs.swift.org/latest/documentation/swift/asyncflatmapsequence/iterator) · [AsyncMapSequence.Iterator](https://docs.swift.org/latest/documentation/swift/asyncmapsequence/iterator) · [AsyncPrefixSequence.Iterator](https://docs.swift.org/latest/documentation/swift/asyncprefixsequence/iterator) · [AsyncPrefixWhileSequence.Iterator](https://docs.swift.org/latest/documentation/swift/asyncprefixwhilesequence/iterator) · [AsyncStream.Iterator](https://docs.swift.org/latest/documentation/swift/asyncstream/iterator) · [AsyncThrowingCompactMapSequence.Iterator](https://docs.swift.org/latest/documentation/swift/asyncthrowingcompactmapsequence/iterator) · [AsyncThrowingDropWhileSequence.Iterator](https://docs.swift.org/latest/documentation/swift/asyncthrowingdropwhilesequence/iterator) · [AsyncThrowingFilterSequence.Iterator](https://docs.swift.org/latest/documentation/swift/asyncthrowingfiltersequence/iterator) · [AsyncThrowingFlatMapSequence.Iterator](https://docs.swift.org/latest/documentation/swift/asyncthrowingflatmapsequence/iterator) · [AsyncThrowingMapSequence.Iterator](https://docs.swift.org/latest/documentation/swift/asyncthrowingmapsequence/iterator) · [AsyncThrowingPrefixWhileSequence.Iterator](https://docs.swift.org/latest/documentation/swift/asyncthrowingprefixwhilesequence/iterator) · [AsyncThrowingStream.Iterator](https://docs.swift.org/latest/documentation/swift/asyncthrowingstream/iterator) · [Observations.Iterator](https://docs.swift.org/latest/documentation/observation/observations/iterator) · [TaskGroup.Iterator](https://docs.swift.org/latest/documentation/swift/taskgroup/iterator) · [ThrowingTaskGroup.Iterator](https://docs.swift.org/latest/documentation/swift/throwingtaskgroup/iterator)
## Creating an Iterator

- [makeAsyncIterator()](https://docs.swift.org/latest/documentation/swift/asyncsequence/makeasynciterator())
- [AsyncIterator](https://docs.swift.org/latest/documentation/swift/asyncsequence/asynciterator)
- [Element](https://docs.swift.org/latest/documentation/swift/asyncsequence/element)