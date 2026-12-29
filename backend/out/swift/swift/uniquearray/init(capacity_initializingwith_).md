
# init(capacity:initializingWith:)

Creates a new array with the specified capacity, directly initializing its storage using an output span.
```swift
init<E>(capacity: Int, initializingWith body: (inout OutputSpan<Element>) throws(E) -> Void) throws(E) where E : Error
```

## Parameters

The storage capacity of the new array.
A callback that gets called at most once to directly populate newly reserved storage within the array. The function is allowed to add fewer than `capacity` items. The array is initialized with however many items the callback adds to the output span before it returns (or before it throws an error).