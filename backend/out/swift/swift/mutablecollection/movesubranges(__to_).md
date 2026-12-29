
# moveSubranges(\_:to:)

Moves the elements in the given subranges to just before the element at the specified index.
```swift
@discardableResult mutating func moveSubranges(_ subranges: RangeSet<Index>, to insertionPoint: Index) -> Range<Index>
```

## Parameters

The subranges of the elements to move.
The index to use as the destination of the elements.
## Return Value

The new bounds of the moved elements.
## Discussion

This example finds all the uppercase letters in the array and then moves them to between `"i"` and `"j"`.
```swift
var letters = Array("ABCdeFGhijkLMNOp")
let uppercaseRanges = letters.indices(where: { $0.isUppercase })
let rangeOfUppercase = letters.moveSubranges(uppercaseRanges, to: 10)
// String(letters) == "dehijABCFGLMNOkp"
// rangeOfUppercase == 5..<14
```

O(*n* log *n*) where *n* is the length of the collection.