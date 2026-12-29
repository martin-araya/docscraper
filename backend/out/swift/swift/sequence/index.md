
# Sequence

A type that provides sequential, iterated access to its elements.
```swift
protocol Sequence<Element>
```

## Overview

A sequence is a list of values that you can step through one at a time. The most common way to iterate over the elements of a sequence is to use a `for`-`in` loop:
```swift
let oneTwoThree = 1...3
for number in oneTwoThree {
    print(number)
}
// Prints "1"
// Prints "2"
// Prints "3"
```

While seemingly simple, this capability gives you access to a large number of operations that you can perform on any sequence. As an example, to check whether a sequence includes a particular value, you can test each value sequentially until you’ve found a match or reached the end of the sequence. This example checks to see whether a particular insect is in an array.
```swift
let bugs = ["Aphid", "Bumblebee", "Cicada", "Damselfly", "Earwig"]
var hasMosquito = false
for bug in bugs {
    if bug == "Mosquito" {
        hasMosquito = true
        break
    }
}
print("'bugs' has a mosquito: \(hasMosquito)")
// Prints "'bugs' has a mosquito: false"
```

The `Sequence` protocol provides default implementations for many common operations that depend on sequential access to a sequence’s values. For clearer, more concise code, the example above could use the array’s `contains(_:)` method, which every sequence inherits from `Sequence`, instead of iterating manually:
```swift
if bugs.contains("Mosquito") {
    print("Break out the bug spray.")
} else {
    print("Whew, no mosquitos!")
}
// Prints "Whew, no mosquitos!"
```

## Repeated Access

The `Sequence` protocol makes no requirement on conforming types regarding whether they will be destructively consumed by iteration. As a consequence, don’t assume that multiple `for`-`in` loops on a sequence will either resume iteration or restart from the beginning:
```swift
for element in sequence {
    if ... some condition { break }
}

for element in sequence {
    // No defined behavior
}
```

In this case, you cannot assume either that a sequence will be consumable and will resume iteration, or that a sequence is a collection and will restart iteration from the first element. A conforming sequence that is not a collection is allowed to produce an arbitrary sequence of elements in the second `for`-`in` loop.
To establish that a type you’ve created supports nondestructive iteration, add conformance to the `Collection` protocol.
## Conforming to the Sequence Protocol

Making your own custom types conform to `Sequence` enables many useful operations, like `for`-`in` looping and the `contains` method, without much effort. To add `Sequence` conformance to your own custom type, add a `makeIterator()` method that returns an iterator.
Alternatively, if your type can act as its own iterator, implementing the requirements of the `IteratorProtocol` protocol and declaring conformance to both `Sequence` and `IteratorProtocol` are sufficient.
Here’s a definition of a `Countdown` sequence that serves as its own iterator. The `makeIterator()` method is provided as a default implementation.
```swift
struct Countdown: Sequence, IteratorProtocol {
    var count: Int

    mutating func next() -> Int? {
        if count == 0 {
            return nil
        } else {
            defer { count -= 1 }
            return count
        }
    }
}

let threeToGo = Countdown(count: 3)
for i in threeToGo {
    print(i)
}
// Prints "3"
// Prints "2"
// Prints "1"
```

## Expected Performance

A sequence should provide its iterator in O(1). The `Sequence` protocol makes no other requirements about element access, so routines that traverse a sequence should be considered O(*n*) unless documented otherwise.
## Inherited By

[BidirectionalCollection](https://docs.swift.org/latest/documentation/swift/bidirectionalcollection) · [Collection](https://docs.swift.org/latest/documentation/swift/collection) · [CxxMutableRandomAccessCollection](https://docs.swift.org/latest/documentation/cxx/cxxmutablerandomaccesscollection) · [CxxRandomAccessCollection](https://docs.swift.org/latest/documentation/cxx/cxxrandomaccesscollection) · [CxxSequence](https://docs.swift.org/latest/documentation/cxx/cxxsequence) · [LazyCollectionProtocol](https://docs.swift.org/latest/documentation/swift/lazycollectionprotocol) · [LazySequenceProtocol](https://docs.swift.org/latest/documentation/swift/lazysequenceprotocol) · [MutableCollection](https://docs.swift.org/latest/documentation/swift/mutablecollection) · [RandomAccessCollection](https://docs.swift.org/latest/documentation/swift/randomaccesscollection) · [RangeReplaceableCollection](https://docs.swift.org/latest/documentation/swift/rangereplaceablecollection) · [StringProtocol](https://docs.swift.org/latest/documentation/swift/stringprotocol)
## Conforming Types

[AnyBidirectionalCollection](https://docs.swift.org/latest/documentation/swift/anybidirectionalcollection) · [AnyCollection](https://docs.swift.org/latest/documentation/swift/anycollection) · [AnyIterator](https://docs.swift.org/latest/documentation/swift/anyiterator) · [AnyRandomAccessCollection](https://docs.swift.org/latest/documentation/swift/anyrandomaccesscollection) · [AnyRegexOutput](https://docs.swift.org/latest/documentation/swift/anyregexoutput) · [AnySequence](https://docs.swift.org/latest/documentation/swift/anysequence) · [Array](https://docs.swift.org/latest/documentation/swift/array) · [ArraySlice](https://docs.swift.org/latest/documentation/swift/arrayslice) · [ClosedRange](https://docs.swift.org/latest/documentation/swift/closedrange) · [CollectionDifference](https://docs.swift.org/latest/documentation/swift/collectiondifference) · [CollectionOfOne](https://docs.swift.org/latest/documentation/swift/collectionofone) · [ContiguousArray](https://docs.swift.org/latest/documentation/swift/contiguousarray) · [DefaultIndices](https://docs.swift.org/latest/documentation/swift/defaultindices) · [Dictionary](https://docs.swift.org/latest/documentation/swift/dictionary) · [Dictionary.Keys](https://docs.swift.org/latest/documentation/swift/dictionary/keys-swift.struct) · [Dictionary.Values](https://docs.swift.org/latest/documentation/swift/dictionary/values-swift.struct) · [DiscontiguousSlice](https://docs.swift.org/latest/documentation/swift/discontiguousslice) · [DropFirstSequence](https://docs.swift.org/latest/documentation/swift/dropfirstsequence) · [DropWhileSequence](https://docs.swift.org/latest/documentation/swift/dropwhilesequence) · [EmptyCollection](https://docs.swift.org/latest/documentation/swift/emptycollection) · [EmptyCollection.Iterator](https://docs.swift.org/latest/documentation/swift/emptycollection/iterator) · [EnumeratedSequence](https://docs.swift.org/latest/documentation/swift/enumeratedsequence) · [EnumeratedSequence.Iterator](https://docs.swift.org/latest/documentation/swift/enumeratedsequence/iterator) · [FlattenSequence](https://docs.swift.org/latest/documentation/swift/flattensequence) · [FlattenSequence.Iterator](https://docs.swift.org/latest/documentation/swift/flattensequence/iterator) · [ImageMap](https://docs.swift.org/latest/documentation/runtime/imagemap) · [IndexingIterator](https://docs.swift.org/latest/documentation/swift/indexingiterator) · [Int.Words](https://docs.swift.org/latest/documentation/swift/int/words-swift.struct) · [Int16.Words](https://docs.swift.org/latest/documentation/swift/int16/words-swift.struct) · [Int32.Words](https://docs.swift.org/latest/documentation/swift/int32/words-swift.struct) · [Int64.Words](https://docs.swift.org/latest/documentation/swift/int64/words-swift.struct) · [Int8.Words](https://docs.swift.org/latest/documentation/swift/int8/words-swift.struct) · [IteratorSequence](https://docs.swift.org/latest/documentation/swift/iteratorsequence) · [JoinedSequence](https://docs.swift.org/latest/documentation/swift/joinedsequence) · [KeyValuePairs](https://docs.swift.org/latest/documentation/swift/keyvaluepairs) · [LazyDropWhileSequence](https://docs.swift.org/latest/documentation/swift/lazydropwhilesequence) · [LazyFilterSequence](https://docs.swift.org/latest/documentation/swift/lazyfiltersequence) · [LazyFilterSequence.Iterator](https://docs.swift.org/latest/documentation/swift/lazyfiltersequence/iterator) · [LazyMapSequence](https://docs.swift.org/latest/documentation/swift/lazymapsequence) · [LazyMapSequence.Iterator](https://docs.swift.org/latest/documentation/swift/lazymapsequence/iterator) · [LazyPrefixWhileSequence](https://docs.swift.org/latest/documentation/swift/lazyprefixwhilesequence) · [LazyPrefixWhileSequence.Iterator](https://docs.swift.org/latest/documentation/swift/lazyprefixwhilesequence/iterator) · [LazySequence](https://docs.swift.org/latest/documentation/swift/lazysequence) · [PartialRangeFrom](https://docs.swift.org/latest/documentation/swift/partialrangefrom) · [PrefixSequence](https://docs.swift.org/latest/documentation/swift/prefixsequence) · [Range](https://docs.swift.org/latest/documentation/swift/range) · [RangeSet.Ranges](https://docs.swift.org/latest/documentation/swift/rangeset/ranges-swift.struct) · [Repeated](https://docs.swift.org/latest/documentation/swift/repeated) · [ReversedCollection](https://docs.swift.org/latest/documentation/swift/reversedcollection) · [ReversedCollection.Iterator](https://docs.swift.org/latest/documentation/swift/reversedcollection/iterator) · [Set](https://docs.swift.org/latest/documentation/swift/set) · [Slice](https://docs.swift.org/latest/documentation/swift/slice) · [StrideThrough](https://docs.swift.org/latest/documentation/swift/stridethrough) · [StrideTo](https://docs.swift.org/latest/documentation/swift/strideto) · [String](https://docs.swift.org/latest/documentation/swift/string) · [String.UTF16View](https://docs.swift.org/latest/documentation/swift/string/utf16view) · [String.UTF8View](https://docs.swift.org/latest/documentation/swift/string/utf8view) · [String.UnicodeScalarView](https://docs.swift.org/latest/documentation/swift/string/unicodescalarview) · [Substring](https://docs.swift.org/latest/documentation/swift/substring) · [Substring.UTF16View](https://docs.swift.org/latest/documentation/swift/substring/utf16view) · [Substring.UTF8View](https://docs.swift.org/latest/documentation/swift/substring/utf8view) · [Substring.UnicodeScalarView](https://docs.swift.org/latest/documentation/swift/substring/unicodescalarview) · [UInt.Words](https://docs.swift.org/latest/documentation/swift/uint/words-swift.struct) · [UInt128.Words](https://docs.swift.org/latest/documentation/swift/uint128/words-swift.struct) · [UInt16.Words](https://docs.swift.org/latest/documentation/swift/uint16/words-swift.struct) · [UInt32.Words](https://docs.swift.org/latest/documentation/swift/uint32/words-swift.struct) · [UInt64.Words](https://docs.swift.org/latest/documentation/swift/uint64/words-swift.struct) · [UInt8.Words](https://docs.swift.org/latest/documentation/swift/uint8/words-swift.struct) · [UnfoldSequence](https://docs.swift.org/latest/documentation/swift/unfoldsequence) · [Unicode.Scalar.UTF16View](https://docs.swift.org/latest/documentation/swift/unicode/scalar/utf16view) · [Unicode.Scalar.UTF8View](https://docs.swift.org/latest/documentation/swift/unicode/scalar/utf8view) · [UnsafeBufferPointer](https://docs.swift.org/latest/documentation/swift/unsafebufferpointer) · [UnsafeMutableBufferPointer](https://docs.swift.org/latest/documentation/swift/unsafemutablebufferpointer) · [UnsafeMutableRawBufferPointer](https://docs.swift.org/latest/documentation/swift/unsafemutablerawbufferpointer) · [UnsafeRawBufferPointer](https://docs.swift.org/latest/documentation/swift/unsaferawbufferpointer) · [UnsafeRawBufferPointer.Iterator](https://docs.swift.org/latest/documentation/swift/unsaferawbufferpointer/iterator) · [Zip2Sequence](https://docs.swift.org/latest/documentation/swift/zip2sequence)
## First Steps

- [IteratorProtocol](https://docs.swift.org/latest/documentation/swift/iteratorprotocol)
- [Collection](https://docs.swift.org/latest/documentation/swift/collection)