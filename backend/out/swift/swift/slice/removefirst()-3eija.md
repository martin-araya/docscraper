
# removeFirst()

Removes and returns the first element of the collection.
```swift
@discardableResult mutating func removeFirst() -> Element
```

## Return Value

The first element of the collection.
## Discussion

The collection must not be empty.
Calling this method may invalidate all saved indices of this collection. Do not rely on a previously stored index value after altering a collection with any operation that can change its length.
O(1)