
# append(copying:)

Copies the elements of a sequence to the end of this array.
```swift
mutating func append(copying newElements: some Sequence<Element>)
```

## Parameters

The new elements to copy into the array.
## Discussion

If the array does not have sufficient capacity to hold enough elements, then this reallocates the array’s storage to extend its capacity, using a geometric growth rate. If the input sequence does not provide a precise estimate of its count, then the array’s storage may need to be resized more than once.
O(*m*), where *m* is the length of `newElements`, when amortized over many invocations over the same array.