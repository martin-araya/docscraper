
# filter(\_:)

Inherited from `Sequence.filter(_:)`.
```swift
consuming func filter<E>(_ isIncluded: (Element) throws(E) -> Bool) throws(E) -> [Element] where E : Error
```