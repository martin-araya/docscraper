
# compactMap(\_:)

Returns the non-`nil` results of mapping the given transformation over this sequence.
```swift
func compactMap<ElementOfResult>(_ transform: @escaping (Elements.Element) -> ElementOfResult?) -> LazyMapSequence<LazyFilterSequence<LazyMapSequence<Elements, ElementOfResult?>>, ElementOfResult>
```

## Parameters

A closure that accepts an element of this sequence as its argument and returns an optional value.
## Discussion

Use this method to receive a sequence of non-optional values when your transformation produces an optional value.
O(1)