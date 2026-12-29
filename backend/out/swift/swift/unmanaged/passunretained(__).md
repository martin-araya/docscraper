
# passUnretained(\_:)

Creates an unmanaged reference without performing an unbalanced retain.
```swift
static func passUnretained(_ value: Instance) -> Unmanaged
```

## Parameters

A class instance.
## Return Value

An unmanaged reference to the object passed as `value`.
## Discussion

This is useful when passing a reference to an API which Swift does not know the ownership rules for, but you know that the API expects you to pass the object at +0.
```swift
CFArraySetValueAtIndex(.passUnretained(array), i,
                       .passUnretained(object))
```