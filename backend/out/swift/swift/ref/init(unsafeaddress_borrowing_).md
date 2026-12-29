
# init(unsafeAddress:borrowing:)

Unsafely initializes an instance of `Ref` using the given ‘unsafeAddress’ as the reference based on the borrowed lifetime of the given ‘owner’ argument.
```swift
@_lifetime(borrow owner) init<Owner>(unsafeAddress pointer: UnsafePointer<Value>, borrowing owner: borrowing Owner) where Owner : ~Copyable, Owner : ~Escapable
```

## Parameters

The address to use to reference an instance of type `Value`.
The owning instance that this `Ref` instance’s lifetime is based on.