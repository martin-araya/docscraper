
# append(\_:)

Adds an element to the end of the array.
```swift
mutating func append(_ item: consuming Element)
```

## Parameters

The element to append to the collection.
## Discussion

If the array does not have sufficient capacity to hold any more elements, then this reallocates the array’s storage to grow its capacity, using a geometric growth rate.
O(1) as amortized over many invocations on the same array.