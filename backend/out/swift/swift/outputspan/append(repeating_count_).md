
# append(repeating:count:)

Repeatedly append an element to this span.
```swift
@lifetime(self: copy self) mutating func append(repeating repeatedValue: Element, count: Int)
```

## Parameters

The element to append repeatedly.
The number of times to append `repeatedValue`. `count` must not exceed `freeCapacity`.