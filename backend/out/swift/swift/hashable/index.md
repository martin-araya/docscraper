
# Hashable

A type that can be hashed into a `Hasher` to produce an integer hash value.
```swift
protocol Hashable : Equatable, ~Copyable, ~Escapable
```

## Requirements

- [Adopting Common Protocols](https://docs.swift.org/latest/documentation/swift/adopting-common-protocols)

## Overview

You can use any type that conforms to the `Hashable` protocol in a set or as a dictionary key. Many types in the standard library conform to `Hashable`: Strings, integers, floating-point and Boolean values, and even sets are hashable by default. Some other types, such as optionals, arrays and ranges automatically become hashable when their type arguments implement the same.
Your own custom types can be hashable as well. When you define an enumeration without associated values, it gains `Hashable` conformance automatically, and you can add `Hashable` conformance to your other custom types by implementing the `hash(into:)` method. For structs whose stored properties are all `Hashable`, and for enum types that have all-`Hashable` associated values, the compiler is able to provide an implementation of `hash(into:)` automatically.
Hashing a value means feeding its essential components into a hash function, represented by the `Hasher` type. Essential components are those that contribute to the type’s implementation of `Equatable`. Two instances that are equal must feed the same values to `Hasher` in `hash(into:)`, in the same order.
## Conforming to the Hashable Protocol

To use your own custom type in a set or as the key type of a dictionary, add `Hashable` conformance to your type. The `Hashable` protocol inherits from the `Equatable` protocol, so you must also satisfy that protocol’s requirements.
The compiler automatically synthesizes your custom type’s `Hashable` and requirements when you declare `Hashable` conformance in the type’s original declaration and your type meets these criteria:
- For a `struct`, all its stored properties must conform to `Hashable`.
- For an `enum`, all its associated values must conform to `Hashable`. (An `enum` without associated values has `Hashable` conformance even without the declaration.)

To customize your type’s `Hashable` conformance, to adopt `Hashable` in a type that doesn’t meet the criteria listed above, or to extend an existing type to conform to `Hashable`, implement the `hash(into:)` method in your custom type.
In your `hash(into:)` implementation, call `combine(_:)` on the provided `Hasher` instance with the essential components of your type. To ensure that your type meets the semantic requirements of the `Hashable` and `Equatable` protocols, it’s a good idea to also customize your type’s `Equatable` conformance to match.
As an example, consider a `GridPoint` type that describes a location in a grid of buttons. Here’s the initial declaration of the `GridPoint` type:
```swift
/// A point in an x-y coordinate system.
struct GridPoint {
    var x: Int
    var y: Int
}
```

You’d like to create a set of the grid points where a user has already tapped. Because the `GridPoint` type is not hashable yet, it can’t be used in a set. To add `Hashable` conformance, provide an `==` operator function and implement the `hash(into:)` method.
```swift
extension GridPoint: Hashable {
    static func == (lhs: GridPoint, rhs: GridPoint) -> Bool {
        return lhs.x == rhs.x && lhs.y == rhs.y
    }

    func hash(into hasher: inout Hasher) {
        hasher.combine(x)
        hasher.combine(y)
    }
}
```

The `hash(into:)` method in this example feeds the grid point’s `x` and `y` properties into the provided hasher. These properties are the same ones used to test for equality in the `==` operator function.
Now that `GridPoint` conforms to the `Hashable` protocol, you can create a set of previously tapped grid points.
```swift
var tappedPoints: Set = [GridPoint(x: 2, y: 3), GridPoint(x: 4, y: 1)]
let nextTap = GridPoint(x: 0, y: 1)
if tappedPoints.contains(nextTap) {
    print("Already tapped at (\(nextTap.x), \(nextTap.y)).")
} else {
    tappedPoints.insert(nextTap)
    print("New tap detected at (\(nextTap.x), \(nextTap.y)).")
}
// Prints "New tap detected at (0, 1).")
```

## Inherits From

[Equatable](https://docs.swift.org/latest/documentation/swift/equatable)
## Inherited By

[BinaryFloatingPoint](https://docs.swift.org/latest/documentation/swift/binaryfloatingpoint) · [BinaryInteger](https://docs.swift.org/latest/documentation/swift/binaryinteger) · [DistributedActor](https://docs.swift.org/latest/documentation/distributed/distributedactor) · [FixedWidthInteger](https://docs.swift.org/latest/documentation/swift/fixedwidthinteger) · [FloatingPoint](https://docs.swift.org/latest/documentation/swift/floatingpoint) · [InstantProtocol](https://docs.swift.org/latest/documentation/swift/instantprotocol) · [SIMD](https://docs.swift.org/latest/documentation/swift/simd) · [SignedInteger](https://docs.swift.org/latest/documentation/swift/signedinteger) · [StringProtocol](https://docs.swift.org/latest/documentation/swift/stringprotocol) · [UnsignedInteger](https://docs.swift.org/latest/documentation/swift/unsignedinteger)
## Conforming Types

[AnyHashable](https://docs.swift.org/latest/documentation/swift/anyhashable) · [AnyKeyPath](https://docs.swift.org/latest/documentation/swift/anykeypath) · [Array](https://docs.swift.org/latest/documentation/swift/array) · [ArraySlice](https://docs.swift.org/latest/documentation/swift/arrayslice) · [AsyncStream.Continuation](https://docs.swift.org/latest/documentation/swift/asyncstream/continuation) · [AsyncStream.Continuation.Termination](https://docs.swift.org/latest/documentation/swift/asyncstream/continuation/termination) · [AsyncThrowingStream.Continuation](https://docs.swift.org/latest/documentation/swift/asyncthrowingstream/continuation) · [AtomicLoadOrdering](https://docs.swift.org/latest/documentation/synchronization/atomicloadordering) · [AtomicStoreOrdering](https://docs.swift.org/latest/documentation/synchronization/atomicstoreordering) · [AtomicUpdateOrdering](https://docs.swift.org/latest/documentation/synchronization/atomicupdateordering) · [AutoreleasingUnsafeMutablePointer](https://docs.swift.org/latest/documentation/swift/autoreleasingunsafemutablepointer) · [Backtrace.Address](https://docs.swift.org/latest/documentation/runtime/backtrace/address) · [Backtrace.UnwindAlgorithm](https://docs.swift.org/latest/documentation/runtime/backtrace/unwindalgorithm) · [Bool](https://docs.swift.org/latest/documentation/swift/bool) · [ByteOrder](https://docs.swift.org/latest/documentation/swift/byteorder) · [Character](https://docs.swift.org/latest/documentation/swift/character) · [ClosedRange](https://docs.swift.org/latest/documentation/swift/closedrange) · [ClosedRange.Index](https://docs.swift.org/latest/documentation/swift/closedrange/index) · [CodingUserInfoKey](https://docs.swift.org/latest/documentation/swift/codinguserinfokey) · [CollectionDifference](https://docs.swift.org/latest/documentation/swift/collectiondifference) · [CollectionDifference.Change](https://docs.swift.org/latest/documentation/swift/collectiondifference/change) · [CollectionDifference.Index](https://docs.swift.org/latest/documentation/swift/collectiondifference/index) · [CollectionOfOne](https://docs.swift.org/latest/documentation/swift/collectionofone) · [ContiguousArray](https://docs.swift.org/latest/documentation/swift/contiguousarray) · [ContinuousClock.Instant](https://docs.swift.org/latest/documentation/swift/continuousclock/instant) · [Dictionary](https://docs.swift.org/latest/documentation/swift/dictionary) · [Dictionary.Index](https://docs.swift.org/latest/documentation/swift/dictionary/index) · [Dictionary.Keys](https://docs.swift.org/latest/documentation/swift/dictionary/keys-swift.struct) · [DiscontiguousSlice](https://docs.swift.org/latest/documentation/swift/discontiguousslice) · [DiscontiguousSlice.Index](https://docs.swift.org/latest/documentation/swift/discontiguousslice/index) · [Double](https://docs.swift.org/latest/documentation/swift/double) · [Duration](https://docs.swift.org/latest/documentation/swift/duration) · [EmptyCollection](https://docs.swift.org/latest/documentation/swift/emptycollection) · [ExecuteDistributedTargetError.ErrorCode](https://docs.swift.org/latest/documentation/distributed/executedistributedtargeterror/errorcode-swift.enum) · [FlattenSequence.Index](https://docs.swift.org/latest/documentation/swift/flattensequence/index) · [Float](https://docs.swift.org/latest/documentation/swift/float) · [Float16](https://docs.swift.org/latest/documentation/swift/float16) · [Float80](https://docs.swift.org/latest/documentation/swift/float80) · [FloatingPointClassification](https://docs.swift.org/latest/documentation/swift/floatingpointclassification) · [FloatingPointRoundingRule](https://docs.swift.org/latest/documentation/swift/floatingpointroundingrule) · [FloatingPointSign](https://docs.swift.org/latest/documentation/swift/floatingpointsign) · [ImageMap](https://docs.swift.org/latest/documentation/runtime/imagemap) · [Int](https://docs.swift.org/latest/documentation/swift/int) · [Int128](https://docs.swift.org/latest/documentation/swift/int128) · [Int16](https://docs.swift.org/latest/documentation/swift/int16) · [Int32](https://docs.swift.org/latest/documentation/swift/int32) · [Int64](https://docs.swift.org/latest/documentation/swift/int64) · [Int8](https://docs.swift.org/latest/documentation/swift/int8) · [KeyPath](https://docs.swift.org/latest/documentation/swift/keypath) · [LazyPrefixWhileSequence.Index](https://docs.swift.org/latest/documentation/swift/lazyprefixwhilesequence/index) · [LocalTestingActorID](https://docs.swift.org/latest/documentation/distributed/localtestingactorid) · [Mirror.DisplayStyle](https://docs.swift.org/latest/documentation/swift/mirror/displaystyle-swift.enum) · [Never](https://docs.swift.org/latest/documentation/swift/never) · [ObjectIdentifier](https://docs.swift.org/latest/documentation/swift/objectidentifier) · [ObservationRegistrar](https://docs.swift.org/latest/documentation/observation/observationregistrar) · [OpaquePointer](https://docs.swift.org/latest/documentation/swift/opaquepointer) · [Optional](https://docs.swift.org/latest/documentation/swift/optional) · [PartialKeyPath](https://docs.swift.org/latest/documentation/swift/partialkeypath) · [Range](https://docs.swift.org/latest/documentation/swift/range) · [RangeSet](https://docs.swift.org/latest/documentation/swift/rangeset) · [RangeSet.Ranges](https://docs.swift.org/latest/documentation/swift/rangeset/ranges-swift.struct) · [ReferenceWritableKeyPath](https://docs.swift.org/latest/documentation/swift/referencewritablekeypath) · [RegexRepetitionBehavior](https://docs.swift.org/latest/documentation/swift/regexrepetitionbehavior) · [RegexSemanticLevel](https://docs.swift.org/latest/documentation/swift/regexsemanticlevel) · [RegexWordBoundaryKind](https://docs.swift.org/latest/documentation/swift/regexwordboundarykind) · [RemoteCallTarget](https://docs.swift.org/latest/documentation/distributed/remotecalltarget) · [Result](https://docs.swift.org/latest/documentation/swift/result) · [ReversedCollection.Index](https://docs.swift.org/latest/documentation/swift/reversedcollection/index) · [SIMD16](https://docs.swift.org/latest/documentation/swift/simd16) · [SIMD2](https://docs.swift.org/latest/documentation/swift/simd2) · [SIMD3](https://docs.swift.org/latest/documentation/swift/simd3) · [SIMD32](https://docs.swift.org/latest/documentation/swift/simd32) · [SIMD4](https://docs.swift.org/latest/documentation/swift/simd4) · [SIMD64](https://docs.swift.org/latest/documentation/swift/simd64) · [SIMD8](https://docs.swift.org/latest/documentation/swift/simd8) · [SIMDMask](https://docs.swift.org/latest/documentation/swift/simdmask) · [Set](https://docs.swift.org/latest/documentation/swift/set) · [Set.Index](https://docs.swift.org/latest/documentation/swift/set/index) · [String](https://docs.swift.org/latest/documentation/swift/string) · [String.Index](https://docs.swift.org/latest/documentation/swift/string/index) · [Substring](https://docs.swift.org/latest/documentation/swift/substring) · [SuspendingClock.Instant](https://docs.swift.org/latest/documentation/swift/suspendingclock/instant) · [SymbolicatedBacktrace.SourceLocation](https://docs.swift.org/latest/documentation/runtime/symbolicatedbacktrace/sourcelocation) · [Task](https://docs.swift.org/latest/documentation/swift/task) · [UInt](https://docs.swift.org/latest/documentation/swift/uint) · [UInt128](https://docs.swift.org/latest/documentation/swift/uint128) · [UInt16](https://docs.swift.org/latest/documentation/swift/uint16) · [UInt32](https://docs.swift.org/latest/documentation/swift/uint32) · [UInt64](https://docs.swift.org/latest/documentation/swift/uint64) · [UInt8](https://docs.swift.org/latest/documentation/swift/uint8) · [Unicode.CanonicalCombiningClass](https://docs.swift.org/latest/documentation/swift/unicode/canonicalcombiningclass) · [Unicode.GeneralCategory](https://docs.swift.org/latest/documentation/swift/unicode/generalcategory) · [Unicode.NumericType](https://docs.swift.org/latest/documentation/swift/unicode/numerictype) · [Unicode.Scalar](https://docs.swift.org/latest/documentation/swift/unicode/scalar) · [Unicode.UTF32](https://docs.swift.org/latest/documentation/swift/unicode/utf32) · [Unicode.UTF8.ValidationError](https://docs.swift.org/latest/documentation/swift/unicode/utf8/validationerror) · [Unicode.UTF8.ValidationError.Kind](https://docs.swift.org/latest/documentation/swift/unicode/utf8/validationerror/kind-swift.struct) · [UniqueArray](https://docs.swift.org/latest/documentation/swift/uniquearray) · [UnownedTaskExecutor](https://docs.swift.org/latest/documentation/swift/unownedtaskexecutor) · [UnsafeCurrentTask](https://docs.swift.org/latest/documentation/swift/unsafecurrenttask) · [UnsafeMutablePointer](https://docs.swift.org/latest/documentation/swift/unsafemutablepointer) · [UnsafeMutableRawPointer](https://docs.swift.org/latest/documentation/swift/unsafemutablerawpointer) · [UnsafePointer](https://docs.swift.org/latest/documentation/swift/unsafepointer) · [UnsafeRawPointer](https://docs.swift.org/latest/documentation/swift/unsaferawpointer) · [WordPair](https://docs.swift.org/latest/documentation/synchronization/wordpair) · [WritableKeyPath](https://docs.swift.org/latest/documentation/swift/writablekeypath)
## Sets and Dictionaries

- [Hasher](https://docs.swift.org/latest/documentation/swift/hasher)