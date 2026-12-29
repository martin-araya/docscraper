
# Equatable

A type that can be compared for value equality.
```swift
protocol Equatable : ~Copyable, ~Escapable
```

## Requirements

- [Adopting Common Protocols](https://docs.swift.org/latest/documentation/swift/adopting-common-protocols)

## Overview

Types that conform to the `Equatable` protocol can be compared for equality using the equal-to operator (`==`) or inequality using the not-equal-to operator (`!=`). Most basic types in the Swift standard library conform to `Equatable`.
Some sequence and collection operations can be used more simply when the elements conform to `Equatable`. For example, to check whether an array contains a particular value, you can pass the value itself to the `contains(_:)` method when the array’s element conforms to `Equatable` instead of providing a closure that determines equivalence. The following example shows how the `contains(_:)` method can be used with an array of strings.
```swift
let students = ["Kofi", "Abena", "Efua", "Kweku", "Akosua"]

let nameToCheck = "Kofi"
if students.contains(nameToCheck) {
    print("\(nameToCheck) is signed up!")
} else {
    print("No record of \(nameToCheck).")
}
// Prints "Kofi is signed up!"
```

## Conforming to the Equatable Protocol

Adding `Equatable` conformance to your custom types means that you can use more convenient APIs when searching for particular instances in a collection. `Equatable` is also the base protocol for the `Hashable` and `Comparable` protocols, which allow more uses of your custom type, such as constructing sets or sorting the elements of a collection.
You can rely on automatic synthesis of the `Equatable` protocol’s requirements for a custom type when you declare `Equatable` conformance in the type’s original declaration and your type meets these criteria:
- For a `struct`, all its stored properties must conform to `Equatable`.
- For an `enum`, all its associated values must conform to `Equatable`. (An `enum` without associated values has `Equatable` conformance even without the declaration.)

To customize your type’s `Equatable` conformance, to adopt `Equatable` in a type that doesn’t meet the criteria listed above, or to extend an existing type to conform to `Equatable`, implement the equal-to operator (`==`) as a static method of your type. The standard library provides an implementation for the not-equal-to operator (`!=`) for any `Equatable` type, which calls the custom `==` function and negates its result.
As an example, consider a `StreetAddress` class that holds the parts of a street address: a house or building number, the street name, and an optional unit number. Here’s the initial declaration of the `StreetAddress` type:
```swift
class StreetAddress {
    let number: String
    let street: String
    let unit: String?

    init(_ number: String, _ street: String, unit: String? = nil) {
        self.number = number
        self.street = street
        self.unit = unit
    }
}
```

Now suppose you have an array of addresses that you need to check for a particular address. To use the `contains(_:)` method without including a closure in each call, extend the `StreetAddress` type to conform to `Equatable`.
```swift
extension StreetAddress: Equatable {
    static func == (lhs: StreetAddress, rhs: StreetAddress) -> Bool {
        return
            lhs.number == rhs.number &&
            lhs.street == rhs.street &&
            lhs.unit == rhs.unit
    }
}
```

The `StreetAddress` type now conforms to `Equatable`. You can use `==` to check for equality between any two instances or call the `Equatable`-constrained `contains(_:)` method.
```swift
let addresses = [StreetAddress("1490", "Grove Street"),
                 StreetAddress("2119", "Maple Avenue"),
                 StreetAddress("1400", "16th Street")]
let home = StreetAddress("1400", "16th Street")

print(addresses[0] == home)
// Prints "false"
print(addresses.contains(home))
// Prints "true"
```

Equality implies substitutability—any two instances that compare equally can be used interchangeably in any code that depends on their values. To maintain substitutability, the `==` operator should take into account all visible aspects of an `Equatable` type. Exposing nonvalue aspects of `Equatable` types other than class identity is discouraged, and any that *are* exposed should be explicitly pointed out in documentation.
Since equality between instances of `Equatable` types is an equivalence relation, any of your custom types that conform to `Equatable` must satisfy three conditions, for any values `a`, `b`, and `c`:
- `` a == a `` is always `true` (Reflexivity)
- `` a == b `` implies `` b == a `` (Symmetry)
- `` a == b `` and `` b == c `` implies `` a == c `` (Transitivity)

Moreover, inequality is the inverse of equality, so any custom implementation of the `!=` operator must guarantee that `` a != b `` implies `` !(a == b) ``. The default implementation of the `!=` operator function satisfies this requirement.
## Equality is Separate From Identity

The identity of a class instance is not part of an instance’s value. Consider a class called `IntegerRef` that wraps an integer value. Here’s the definition for `IntegerRef` and the `==` function that makes it conform to `Equatable`:
```swift
class IntegerRef: Equatable {
    let value: Int
    init(_ value: Int) {
        self.value = value
    }

    static func == (lhs: IntegerRef, rhs: IntegerRef) -> Bool {
        return lhs.value == rhs.value
    }
}
```

The implementation of the `==` function returns the same value whether its two arguments are the same instance or are two different instances with the same integer stored in their `value` properties. For example:
```swift
let a = IntegerRef(100)
let b = IntegerRef(100)

print(a == a, a == b, separator: ", ")
// Prints "true, true"
```

Class instance identity, on the other hand, is compared using the triple-equals identical-to operator (`===`). For example:
```swift
let c = a
print(c === a, c === b, separator: ", ")
// Prints "true, false"
```

## Inherited By

[AdditiveArithmetic](https://docs.swift.org/latest/documentation/swift/additivearithmetic) · [BinaryFloatingPoint](https://docs.swift.org/latest/documentation/swift/binaryfloatingpoint) · [BinaryInteger](https://docs.swift.org/latest/documentation/swift/binaryinteger) · [Comparable](https://docs.swift.org/latest/documentation/swift/comparable) · [DistributedActor](https://docs.swift.org/latest/documentation/distributed/distributedactor) · [DurationProtocol](https://docs.swift.org/latest/documentation/swift/durationprotocol) · [FixedWidthInteger](https://docs.swift.org/latest/documentation/swift/fixedwidthinteger) · [FloatingPoint](https://docs.swift.org/latest/documentation/swift/floatingpoint) · [Hashable](https://docs.swift.org/latest/documentation/swift/hashable) · [InstantProtocol](https://docs.swift.org/latest/documentation/swift/instantprotocol) · [Numeric](https://docs.swift.org/latest/documentation/swift/numeric) · [OptionSet](https://docs.swift.org/latest/documentation/swift/optionset) · [SIMD](https://docs.swift.org/latest/documentation/swift/simd) · [SetAlgebra](https://docs.swift.org/latest/documentation/swift/setalgebra) · [SignedInteger](https://docs.swift.org/latest/documentation/swift/signedinteger) · [SignedNumeric](https://docs.swift.org/latest/documentation/swift/signednumeric) · [Strideable](https://docs.swift.org/latest/documentation/swift/strideable) · [StringProtocol](https://docs.swift.org/latest/documentation/swift/stringprotocol) · [UnsafeCxxContiguousIterator](https://docs.swift.org/latest/documentation/cxx/unsafecxxcontiguousiterator) · [UnsafeCxxInputIterator](https://docs.swift.org/latest/documentation/cxx/unsafecxxinputiterator) · [UnsafeCxxMutableContiguousIterator](https://docs.swift.org/latest/documentation/cxx/unsafecxxmutablecontiguousiterator) · [UnsafeCxxMutableInputIterator](https://docs.swift.org/latest/documentation/cxx/unsafecxxmutableinputiterator) · [UnsafeCxxMutableRandomAccessIterator](https://docs.swift.org/latest/documentation/cxx/unsafecxxmutablerandomaccessiterator) · [UnsafeCxxRandomAccessIterator](https://docs.swift.org/latest/documentation/cxx/unsafecxxrandomaccessiterator) · [UnsignedInteger](https://docs.swift.org/latest/documentation/swift/unsignedinteger)
## Conforming Types

[AnyDerivative](https://docs.swift.org/latest/documentation/_differentiation/anyderivative) · [AnyHashable](https://docs.swift.org/latest/documentation/swift/anyhashable) · [AnyIndex](https://docs.swift.org/latest/documentation/swift/anyindex) · [AnyKeyPath](https://docs.swift.org/latest/documentation/swift/anykeypath) · [Array](https://docs.swift.org/latest/documentation/swift/array) · [Array.DifferentiableView](https://docs.swift.org/latest/documentation/swift/array/differentiableview) · [ArraySlice](https://docs.swift.org/latest/documentation/swift/arrayslice) · [AsyncStream.Continuation](https://docs.swift.org/latest/documentation/swift/asyncstream/continuation) · [AsyncStream.Continuation.Termination](https://docs.swift.org/latest/documentation/swift/asyncstream/continuation/termination) · [AsyncThrowingStream.Continuation](https://docs.swift.org/latest/documentation/swift/asyncthrowingstream/continuation) · [AtomicLoadOrdering](https://docs.swift.org/latest/documentation/synchronization/atomicloadordering) · [AtomicStoreOrdering](https://docs.swift.org/latest/documentation/synchronization/atomicstoreordering) · [AtomicUpdateOrdering](https://docs.swift.org/latest/documentation/synchronization/atomicupdateordering) · [AutoreleasingUnsafeMutablePointer](https://docs.swift.org/latest/documentation/swift/autoreleasingunsafemutablepointer) · [Backtrace.Address](https://docs.swift.org/latest/documentation/runtime/backtrace/address) · [Backtrace.SymbolicationOptions](https://docs.swift.org/latest/documentation/runtime/backtrace/symbolicationoptions) · [Backtrace.UnwindAlgorithm](https://docs.swift.org/latest/documentation/runtime/backtrace/unwindalgorithm) · [Bool](https://docs.swift.org/latest/documentation/swift/bool) · [ByteOrder](https://docs.swift.org/latest/documentation/swift/byteorder) · [Character](https://docs.swift.org/latest/documentation/swift/character) · [ClosedRange](https://docs.swift.org/latest/documentation/swift/closedrange) · [ClosedRange.Index](https://docs.swift.org/latest/documentation/swift/closedrange/index) · [CodingUserInfoKey](https://docs.swift.org/latest/documentation/swift/codinguserinfokey) · [CollectionDifference](https://docs.swift.org/latest/documentation/swift/collectiondifference) · [CollectionDifference.Change](https://docs.swift.org/latest/documentation/swift/collectiondifference/change) · [CollectionDifference.Index](https://docs.swift.org/latest/documentation/swift/collectiondifference/index) · [CollectionOfOne](https://docs.swift.org/latest/documentation/swift/collectionofone) · [ContiguousArray](https://docs.swift.org/latest/documentation/swift/contiguousarray) · [ContinuousClock.Instant](https://docs.swift.org/latest/documentation/swift/continuousclock/instant) · [Dictionary](https://docs.swift.org/latest/documentation/swift/dictionary) · [Dictionary.Index](https://docs.swift.org/latest/documentation/swift/dictionary/index) · [Dictionary.Keys](https://docs.swift.org/latest/documentation/swift/dictionary/keys-swift.struct) · [DiscontiguousSlice](https://docs.swift.org/latest/documentation/swift/discontiguousslice) · [DiscontiguousSlice.Index](https://docs.swift.org/latest/documentation/swift/discontiguousslice/index) · [Double](https://docs.swift.org/latest/documentation/swift/double) · [Duration](https://docs.swift.org/latest/documentation/swift/duration) · [EmptyCollection](https://docs.swift.org/latest/documentation/swift/emptycollection) · [EnumeratedSequence.Index](https://docs.swift.org/latest/documentation/swift/enumeratedsequence/index) · [ExecuteDistributedTargetError.ErrorCode](https://docs.swift.org/latest/documentation/distributed/executedistributedtargeterror/errorcode-swift.enum) · [FlattenSequence.Index](https://docs.swift.org/latest/documentation/swift/flattensequence/index) · [Float](https://docs.swift.org/latest/documentation/swift/float) · [Float16](https://docs.swift.org/latest/documentation/swift/float16) · [Float80](https://docs.swift.org/latest/documentation/swift/float80) · [FloatingPointClassification](https://docs.swift.org/latest/documentation/swift/floatingpointclassification) · [FloatingPointRoundingRule](https://docs.swift.org/latest/documentation/swift/floatingpointroundingrule) · [FloatingPointSign](https://docs.swift.org/latest/documentation/swift/floatingpointsign) · [ImageMap](https://docs.swift.org/latest/documentation/runtime/imagemap) · [Int](https://docs.swift.org/latest/documentation/swift/int) · [Int128](https://docs.swift.org/latest/documentation/swift/int128) · [Int16](https://docs.swift.org/latest/documentation/swift/int16) · [Int32](https://docs.swift.org/latest/documentation/swift/int32) · [Int64](https://docs.swift.org/latest/documentation/swift/int64) · [Int8](https://docs.swift.org/latest/documentation/swift/int8) · [JobPriority](https://docs.swift.org/latest/documentation/swift/jobpriority) · [KeyPath](https://docs.swift.org/latest/documentation/swift/keypath) · [LazyPrefixWhileSequence.Index](https://docs.swift.org/latest/documentation/swift/lazyprefixwhilesequence/index) · [LocalTestingActorID](https://docs.swift.org/latest/documentation/distributed/localtestingactorid) · [ManagedBufferPointer](https://docs.swift.org/latest/documentation/swift/managedbufferpointer) · [Mirror.DisplayStyle](https://docs.swift.org/latest/documentation/swift/mirror/displaystyle-swift.enum) · [Never](https://docs.swift.org/latest/documentation/swift/never) · [ObjectIdentifier](https://docs.swift.org/latest/documentation/swift/objectidentifier) · [ObservationRegistrar](https://docs.swift.org/latest/documentation/observation/observationregistrar) · [ObservationTracking.Event.Kind](https://docs.swift.org/latest/documentation/observation/observationtracking/event/kind-swift.struct) · [ObservationTracking.Options](https://docs.swift.org/latest/documentation/observation/observationtracking/options) · [OpaquePointer](https://docs.swift.org/latest/documentation/swift/opaquepointer) · [Optional](https://docs.swift.org/latest/documentation/swift/optional) · [Optional.TangentVector](https://docs.swift.org/latest/documentation/swift/optional/tangentvector) · [PartialKeyPath](https://docs.swift.org/latest/documentation/swift/partialkeypath) · [Range](https://docs.swift.org/latest/documentation/swift/range) · [RangeSet](https://docs.swift.org/latest/documentation/swift/rangeset) · [RangeSet.Ranges](https://docs.swift.org/latest/documentation/swift/rangeset/ranges-swift.struct) · [ReferenceWritableKeyPath](https://docs.swift.org/latest/documentation/swift/referencewritablekeypath) · [RegexRepetitionBehavior](https://docs.swift.org/latest/documentation/swift/regexrepetitionbehavior) · [RegexSemanticLevel](https://docs.swift.org/latest/documentation/swift/regexsemanticlevel) · [RegexWordBoundaryKind](https://docs.swift.org/latest/documentation/swift/regexwordboundarykind) · [RemoteCallTarget](https://docs.swift.org/latest/documentation/distributed/remotecalltarget) · [Result](https://docs.swift.org/latest/documentation/swift/result) · [ReversedCollection.Index](https://docs.swift.org/latest/documentation/swift/reversedcollection/index) · [SIMD16](https://docs.swift.org/latest/documentation/swift/simd16) · [SIMD2](https://docs.swift.org/latest/documentation/swift/simd2) · [SIMD3](https://docs.swift.org/latest/documentation/swift/simd3) · [SIMD32](https://docs.swift.org/latest/documentation/swift/simd32) · [SIMD4](https://docs.swift.org/latest/documentation/swift/simd4) · [SIMD64](https://docs.swift.org/latest/documentation/swift/simd64) · [SIMD8](https://docs.swift.org/latest/documentation/swift/simd8) · [SIMDMask](https://docs.swift.org/latest/documentation/swift/simdmask) · [SectionCharacteristics](https://docs.swift.org/latest/documentation/runtime/sectioncharacteristics) · [Set](https://docs.swift.org/latest/documentation/swift/set) · [Set.Index](https://docs.swift.org/latest/documentation/swift/set/index) · [String](https://docs.swift.org/latest/documentation/swift/string) · [String.Index](https://docs.swift.org/latest/documentation/swift/string/index) · [Substring](https://docs.swift.org/latest/documentation/swift/substring) · [SuspendingClock.Instant](https://docs.swift.org/latest/documentation/swift/suspendingclock/instant) · [SymbolicatedBacktrace.SourceLocation](https://docs.swift.org/latest/documentation/runtime/symbolicatedbacktrace/sourcelocation) · [Task](https://docs.swift.org/latest/documentation/swift/task) · [TaskPriority](https://docs.swift.org/latest/documentation/swift/taskpriority) · [UInt](https://docs.swift.org/latest/documentation/swift/uint) · [UInt128](https://docs.swift.org/latest/documentation/swift/uint128) · [UInt16](https://docs.swift.org/latest/documentation/swift/uint16) · [UInt32](https://docs.swift.org/latest/documentation/swift/uint32) · [UInt64](https://docs.swift.org/latest/documentation/swift/uint64) · [UInt8](https://docs.swift.org/latest/documentation/swift/uint8) · [Unicode.CanonicalCombiningClass](https://docs.swift.org/latest/documentation/swift/unicode/canonicalcombiningclass) · [Unicode.GeneralCategory](https://docs.swift.org/latest/documentation/swift/unicode/generalcategory) · [Unicode.NumericType](https://docs.swift.org/latest/documentation/swift/unicode/numerictype) · [Unicode.Scalar](https://docs.swift.org/latest/documentation/swift/unicode/scalar) · [Unicode.UTF32](https://docs.swift.org/latest/documentation/swift/unicode/utf32) · [Unicode.UTF8.ValidationError](https://docs.swift.org/latest/documentation/swift/unicode/utf8/validationerror) · [Unicode.UTF8.ValidationError.Kind](https://docs.swift.org/latest/documentation/swift/unicode/utf8/validationerror/kind-swift.struct) · [UnicodeDecodingResult](https://docs.swift.org/latest/documentation/swift/unicodedecodingresult) · [UniqueArray](https://docs.swift.org/latest/documentation/swift/uniquearray) · [UnownedTaskExecutor](https://docs.swift.org/latest/documentation/swift/unownedtaskexecutor) · [UnsafeCurrentTask](https://docs.swift.org/latest/documentation/swift/unsafecurrenttask) · [UnsafeMutablePointer](https://docs.swift.org/latest/documentation/swift/unsafemutablepointer) · [UnsafeMutableRawPointer](https://docs.swift.org/latest/documentation/swift/unsafemutablerawpointer) · [UnsafePointer](https://docs.swift.org/latest/documentation/swift/unsafepointer) · [UnsafeRawPointer](https://docs.swift.org/latest/documentation/swift/unsaferawpointer) · [WordPair](https://docs.swift.org/latest/documentation/synchronization/wordpair) · [WritableKeyPath](https://docs.swift.org/latest/documentation/swift/writablekeypath)
## Equality and Ordering

- [Comparable](https://docs.swift.org/latest/documentation/swift/comparable)
- [Identifiable](https://docs.swift.org/latest/documentation/swift/identifiable)