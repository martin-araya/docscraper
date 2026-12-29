
# init(unsafeAddress:mutating:)

Unsafely initializes an instance of `MutableRef` using the given ‘unsafeAddress’ as the mutable reference based on the mutating lifetime of the given ‘owner’ argument.
```swift
@_lifetime(&owner) init<Owner>(unsafeAddress pointer: UnsafeMutablePointer<Value>, mutating owner: inout Owner) where Owner : ~Copyable, Owner : ~Escapable
```

## Parameters

The address to use to mutably reference an instance of type `Value`.
The owning instance that this `MutableRef` instance’s lifetime is based on.