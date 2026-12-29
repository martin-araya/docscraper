
# bindMemory(to:)

Binds this buffer slice’s memory to the specified type and returns a typed buffer of the bound memory.
```swift
@discardableResult func bindMemory<T>(to type: T.Type) -> UnsafeMutableBufferPointer<T> where T : ~Copyable
```

## Parameters

The type `T` to bind the memory to.
## Return Value

A typed buffer of the newly bound memory. The memory in this region is bound to `T`, but has not been modified in any other way. The typed buffer references `` self.count / MemoryLayout<T>.stride `` instances of `T`.
## Discussion

Use the `bindMemory(to:)` method to bind the memory referenced by this buffer slice to the type `T`. The memory must be uninitialized or initialized to a type that is layout compatible with `T`. If the memory is uninitialized, it is still uninitialized after being bound to `T`.
A memory location may only be bound to one type at a time. The behavior of accessing memory as a type unrelated to its bound type is undefined.