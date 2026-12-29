
# passRetained(\_:)

Creates an unmanaged reference with an unbalanced retain.
```swift
static func passRetained(_ value: Instance) -> Unmanaged
```

## Parameters

A class instance.
## Return Value

An unmanaged reference to the object passed as `value`.
## Discussion

The instance passed as `value` will leak if nothing eventually balances the retain.
This is useful when passing an object to an API which Swift does not know the ownership rules for, but you know that the API expects you to pass the object at +1.