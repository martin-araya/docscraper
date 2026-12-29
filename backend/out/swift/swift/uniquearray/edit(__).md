
# edit(\_:)

Arbitrarily edit the storage underlying this array by invoking a user-supplied closure with a mutable `OutputSpan` view over it. This method calls its function argument at most once, allowing it to arbitrarily modify the contents of the output span it is given. The argument is free to add, remove or reorder any items; however, it is not allowed to replace the span or change its capacity.
```swift
mutating func edit<E, R>(_ body: (inout OutputSpan<Element>) throws(E) -> R) throws(E) -> R where E : Error, R : ~Copyable
```

## Parameters

A function that edits the contents of this array through an `OutputSpan` argument. This method invokes this function at most once.
## Return Value

This method returns the result of its function argument.
## Discussion

When the function argument finishes (whether by returning or throwing an error) the rigid array instance is updated to match the final contents of the output span.
Adds O(1) overhead to the complexity of the function argument.