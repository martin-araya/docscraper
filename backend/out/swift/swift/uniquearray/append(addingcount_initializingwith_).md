
# append(addingCount:initializingWith:)

Append a given number of items to the end of this array by populating an output span.
```swift
mutating func append<E>(addingCount newItemCount: Int, initializingWith initializer: (inout OutputSpan<Element>) throws(E) -> Void) throws(E) where E : Error
```

## Parameters

The number of items to append to the array.
A callback that gets called at most once to directly populate newly reserved storage within the array. The function is allowed to initialize fewer than `uninitializedCount` items. The array is appended however many items the callback adds to the output span before it returns (or before it throws an error).
## Discussion

If the array does not have sufficient capacity to hold the requested number of new elements, then this reallocates the array’s storage to grow its capacity, using a geometric growth rate.
If the callback fails to fully populate its output span or if it throws an error, then the array keeps all items that were successfully initialized before the callback terminated the insertion.
O(`uninitializedCount`)