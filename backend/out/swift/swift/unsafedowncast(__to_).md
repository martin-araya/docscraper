
# unsafeDowncast(\_:to:)

Returns the given instance cast unconditionally to the specified type.
```swift
func unsafeDowncast<T>(_ x: AnyObject, to type: T.Type) -> T where T : AnyObject
```

## Parameters

An instance to cast to type `T`.
The type `T` to which `x` is cast.
## Return Value

The instance `x`, cast to type `T`.
## Discussion

The instance passed as `x` must be an instance of type `T`.
Use this function instead of `unsafeBitcast(_:to:)` because this function is more restrictive and still performs a check in debug builds. In -O builds, no test is performed to ensure that `x` actually has the dynamic type `T`.
This function trades safety for performance. Use `unsafeDowncast(_:to:)` only when you are confident that `` x is T `` always evaluates to `true`, and only after `` x as! T `` has proven to be a performance problem.
## Instance Casting

- [unsafeBitCast(\_:to:)](https://docs.swift.org/latest/documentation/swift/unsafebitcast(_:to:))