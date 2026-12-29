
# replacing(\_:with:subrange:maxReplacements:)

Returns a new collection in which all occurrences of a target sequence are replaced by another collection.
```swift
func replacing<C, Replacement>(_ other: C, with replacement: Replacement, subrange: Range<Index>, maxReplacements: Int = .max) -> Self where C : Collection, Replacement : Collection, Self.Element == C.Element, C.Element == Replacement.Element
```

## Parameters

The sequence to replace.
The new elements to add to the collection.
The range in the collection in which to search for `other`.
A number specifying how many occurrences of `other` to replace. Default is `Int.max`.
## Return Value

A new collection in which all occurrences of `other` in `subrange` of the collection are replaced by `replacement`.