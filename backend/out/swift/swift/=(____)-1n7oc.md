
# \>=(\_:\_:)

Returns a Boolean value indicating whether the first tuple is ordered after or the same as the second in a lexicographical ordering.
```swift
func >= <A, B, C, D, E, F>(lhs: (A, B, C, D, E, F), rhs: (A, B, C, D, E, F)) -> Bool where A : Comparable, B : Comparable, C : Comparable, D : Comparable, E : Comparable, F : Comparable
```

## Parameters

A tuple of `Comparable` elements.
Another tuple of elements of the same type as `lhs`.
## Discussion

Given two tuples `` (a1, a2, ..., aN) `` and `` (b1, b2, ..., bN) ``, the first tuple is after or the same as the second tuple if and only if `` a1 > b1 `` or (`` a1 == b1 `` and `` (a2, ..., aN) >= (b2, ..., bN) ``).
## Tuple Comparison

- [\<(\_:\_:)](https://docs.swift.org/latest/documentation/swift/_(_:_:)-1b1cu)
- [\<(\_:\_:)](https://docs.swift.org/latest/documentation/swift/_(_:_:)-4ck5h)
- [\<(\_:\_:)](https://docs.swift.org/latest/documentation/swift/_(_:_:)-23151)
- [\<(\_:\_:)](https://docs.swift.org/latest/documentation/swift/_(_:_:)-6p1tf)
- [\<(\_:\_:)](https://docs.swift.org/latest/documentation/swift/_(_:_:)-3hhjy)
- [\<(\_:\_:)](https://docs.swift.org/latest/documentation/swift/_(_:_:)-8mgtp)
- [\<=(\_:\_:)](https://docs.swift.org/latest/documentation/swift/_=(_:_:)-16p1e)
- [\<=(\_:\_:)](https://docs.swift.org/latest/documentation/swift/_=(_:_:)-3jpod)
- [\<=(\_:\_:)](https://docs.swift.org/latest/documentation/swift/_=(_:_:)-8u5uu)
- [\<=(\_:\_:)](https://docs.swift.org/latest/documentation/swift/_=(_:_:)-6kea2)
- [\<=(\_:\_:)](https://docs.swift.org/latest/documentation/swift/_=(_:_:)-1hzxz)
- [\<=(\_:\_:)](https://docs.swift.org/latest/documentation/swift/_=(_:_:)-7n746)
- [\>(\_:\_:)](https://docs.swift.org/latest/documentation/swift/_(_:_:)-yktb)
- [\>(\_:\_:)](https://docs.swift.org/latest/documentation/swift/_(_:_:)-4xg09)
- [\>(\_:\_:)](https://docs.swift.org/latest/documentation/swift/_(_:_:)-7p512)