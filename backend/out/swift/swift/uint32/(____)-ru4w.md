
# \>(\_:\_:)

Returns a Boolean value indicating whether the value of the first argument is greater than that of the second argument.
```swift
static func > <Other>(lhs: Self, rhs: Other) -> Bool where Other : BinaryInteger
```

## Parameters

An integer to compare.
Another integer to compare.
## Discussion

You can compare instances of any `BinaryInteger` types using the greater-than operator (`>`), even if the two instances are of different types.