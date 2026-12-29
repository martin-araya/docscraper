
# map(\_:)

Returns a `LazyMapSequence` over this `Sequence`.  The elements of the result are computed lazily, each time they are read, by calling `transform` function on a base element.
```swift
func map<U>(_ transform: @escaping (Element) -> U) -> LazyMapSequence<Elements, U>
```