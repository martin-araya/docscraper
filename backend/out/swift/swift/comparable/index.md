
# Comparable

A type that can be compared using the relational operators `<`, `<=`, `>=`, and `>`.
```swift
protocol Comparable : Equatable, ~Copyable, ~Escapable
```

## Overview

The `Comparable` protocol is used for types that have an inherent order, such as numbers and strings. Many types in the standard library already conform to the `Comparable` protocol. Add `Comparable` conformance to your own custom types when you want to be able to compare instances using relational operators or use standard library methods that are designed for `Comparable` types.
The most familiar use of relational operators is to compare numbers, as in the following example:
```swift
let currentTemp = 73

if currentTemp >= 90 {
    print("It's a scorcher!")
} else if currentTemp < 65 {
    print("Might need a sweater today.")
} else {
    print("Seems like picnic weather!")
}
// Prints "Seems like picnic weather!"
```

You can use special versions of some sequence and collection operations when working with a `Comparable` type. For example, if your array’s elements conform to `Comparable`, you can call the `sort()` method without using arguments to sort the elements of your array in ascending order.
```swift
var measurements = [1.1, 1.5, 2.9, 1.2, 1.5, 1.3, 1.2]
measurements.sort()
print(measurements)
// Prints "[1.1, 1.2, 1.2, 1.3, 1.5, 1.5, 2.9]"
```

## Conforming to the Comparable Protocol

Types with Comparable conformance implement the less-than operator (`<`) and the equal-to operator (`==`). These two operations impose a strict total order on the values of a type, in which exactly one of the following must be true for any two values `a` and `b`:
- `` a == b ``
- `` a < b ``
- `` b < a ``

In addition, the following conditions must hold:
- `` a < a `` is always `false` (Irreflexivity)
- `` a < b `` implies `` !(b < a) `` (Asymmetry)
- `` a < b `` and `` b < c `` implies `` a < c `` (Transitivity)

To add `Comparable` conformance to your custom types, define the `<` and `==` operators as static methods of your types. The `==` operator is a requirement of the `Equatable` protocol, which `Comparable` extends—see that protocol’s documentation for more information about equality in Swift. Because default implementations of the remainder of the relational operators are provided by the standard library, you’ll be able to use `!=`, `>`, `<=`, and `>=` with instances of your type without any further code.
As an example, here’s an implementation of a `Date` structure that stores the year, month, and day of a date:
```swift
struct Date {
    let year: Int
    let month: Int
    let day: Int
}
```

To add `Comparable` conformance to `Date`, first declare conformance to `Comparable` and implement the `<` operator function.
```swift
extension Date: Comparable {
    static func < (lhs: Date, rhs: Date) -> Bool {
        if lhs.year != rhs.year {
            return lhs.year < rhs.year
        } else if lhs.month != rhs.month {
            return lhs.month < rhs.month
        } else {
            return lhs.day < rhs.day
        }
    }
```

This function uses the least specific nonmatching property of the date to determine the result of the comparison. For example, if the two `year` properties are equal but the two `month` properties are not, the date with the lesser value for `month` is the lesser of the two dates.
Next, implement the `==` operator function, the requirement inherited from the `Equatable` protocol.
```swift
    static func == (lhs: Date, rhs: Date) -> Bool {
        return lhs.year == rhs.year && lhs.month == rhs.month
            && lhs.day == rhs.day
    }
}
```

Two `Date` instances are equal if each of their corresponding properties is equal.
Now that `Date` conforms to `Comparable`, you can compare instances of the type with any of the relational operators. The following example compares the date of the first moon landing with the release of David Bowie’s song “Space Oddity”:
```swift
let spaceOddity = Date(year: 1969, month: 7, day: 11)   // July 11, 1969
let moonLanding = Date(year: 1969, month: 7, day: 20)   // July 20, 1969
if moonLanding > spaceOddity {
    print("Major Tom stepped through the door first.")
} else {
    print("David Bowie was following in Neil Armstrong's footsteps.")
}
// Prints "Major Tom stepped through the door first."
```

Note that the `>` operator provided by the standard library is used in this example, not the `<` operator implemented above.
A conforming type may contain a subset of values which are treated as exceptional—that is, values that are outside the domain of meaningful arguments for the purposes of the `Comparable` protocol. For example, the special “not a number” value for floating-point types (`FloatingPoint.nan`) compares as neither less than, greater than, nor equal to any normal floating-point value. Exceptional values need not take part in the strict total order.
## Inherits From

[Equatable](https://docs.swift.org/latest/documentation/swift/equatable)
## Inherited By

[BinaryFloatingPoint](https://docs.swift.org/latest/documentation/swift/binaryfloatingpoint) · [BinaryInteger](https://docs.swift.org/latest/documentation/swift/binaryinteger) · [DurationProtocol](https://docs.swift.org/latest/documentation/swift/durationprotocol) · [FixedWidthInteger](https://docs.swift.org/latest/documentation/swift/fixedwidthinteger) · [FloatingPoint](https://docs.swift.org/latest/documentation/swift/floatingpoint) · [InstantProtocol](https://docs.swift.org/latest/documentation/swift/instantprotocol) · [SignedInteger](https://docs.swift.org/latest/documentation/swift/signedinteger) · [Strideable](https://docs.swift.org/latest/documentation/swift/strideable) · [StringProtocol](https://docs.swift.org/latest/documentation/swift/stringprotocol) · [UnsignedInteger](https://docs.swift.org/latest/documentation/swift/unsignedinteger)
## Conforming Types

[AnyIndex](https://docs.swift.org/latest/documentation/swift/anyindex) · [AutoreleasingUnsafeMutablePointer](https://docs.swift.org/latest/documentation/swift/autoreleasingunsafemutablepointer) · [Backtrace.Address](https://docs.swift.org/latest/documentation/runtime/backtrace/address) · [Character](https://docs.swift.org/latest/documentation/swift/character) · [ClosedRange.Index](https://docs.swift.org/latest/documentation/swift/closedrange/index) · [CollectionDifference.Index](https://docs.swift.org/latest/documentation/swift/collectiondifference/index) · [ContinuousClock.Instant](https://docs.swift.org/latest/documentation/swift/continuousclock/instant) · [Dictionary.Index](https://docs.swift.org/latest/documentation/swift/dictionary/index) · [DiscontiguousSlice.Index](https://docs.swift.org/latest/documentation/swift/discontiguousslice/index) · [Double](https://docs.swift.org/latest/documentation/swift/double) · [Duration](https://docs.swift.org/latest/documentation/swift/duration) · [EnumeratedSequence.Index](https://docs.swift.org/latest/documentation/swift/enumeratedsequence/index) · [FlattenSequence.Index](https://docs.swift.org/latest/documentation/swift/flattensequence/index) · [Float](https://docs.swift.org/latest/documentation/swift/float) · [Float16](https://docs.swift.org/latest/documentation/swift/float16) · [Float80](https://docs.swift.org/latest/documentation/swift/float80) · [Int](https://docs.swift.org/latest/documentation/swift/int) · [Int128](https://docs.swift.org/latest/documentation/swift/int128) · [Int16](https://docs.swift.org/latest/documentation/swift/int16) · [Int32](https://docs.swift.org/latest/documentation/swift/int32) · [Int64](https://docs.swift.org/latest/documentation/swift/int64) · [Int8](https://docs.swift.org/latest/documentation/swift/int8) · [JobPriority](https://docs.swift.org/latest/documentation/swift/jobpriority) · [LazyPrefixWhileSequence.Index](https://docs.swift.org/latest/documentation/swift/lazyprefixwhilesequence/index) · [Never](https://docs.swift.org/latest/documentation/swift/never) · [ObjectIdentifier](https://docs.swift.org/latest/documentation/swift/objectidentifier) · [ReversedCollection.Index](https://docs.swift.org/latest/documentation/swift/reversedcollection/index) · [Set.Index](https://docs.swift.org/latest/documentation/swift/set/index) · [String](https://docs.swift.org/latest/documentation/swift/string) · [String.Index](https://docs.swift.org/latest/documentation/swift/string/index) · [Substring](https://docs.swift.org/latest/documentation/swift/substring) · [SuspendingClock.Instant](https://docs.swift.org/latest/documentation/swift/suspendingclock/instant) · [TaskPriority](https://docs.swift.org/latest/documentation/swift/taskpriority) · [UInt](https://docs.swift.org/latest/documentation/swift/uint) · [UInt128](https://docs.swift.org/latest/documentation/swift/uint128) · [UInt16](https://docs.swift.org/latest/documentation/swift/uint16) · [UInt32](https://docs.swift.org/latest/documentation/swift/uint32) · [UInt64](https://docs.swift.org/latest/documentation/swift/uint64) · [UInt8](https://docs.swift.org/latest/documentation/swift/uint8) · [Unicode.CanonicalCombiningClass](https://docs.swift.org/latest/documentation/swift/unicode/canonicalcombiningclass) · [Unicode.Scalar](https://docs.swift.org/latest/documentation/swift/unicode/scalar) · [UnsafeMutablePointer](https://docs.swift.org/latest/documentation/swift/unsafemutablepointer) · [UnsafeMutableRawPointer](https://docs.swift.org/latest/documentation/swift/unsafemutablerawpointer) · [UnsafePointer](https://docs.swift.org/latest/documentation/swift/unsafepointer) · [UnsafeRawPointer](https://docs.swift.org/latest/documentation/swift/unsaferawpointer) · [WordPair](https://docs.swift.org/latest/documentation/synchronization/wordpair)
## Equality and Ordering

- [Equatable](https://docs.swift.org/latest/documentation/swift/equatable)
- [Identifiable](https://docs.swift.org/latest/documentation/swift/identifiable)