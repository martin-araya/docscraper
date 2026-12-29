
# decodeAtomicRepresentation(\_:)

Recovers the logical atomic type `Self` by destroying some `AtomicRepresentation` storage instance returned from an atomic operation.
```swift
static func decodeAtomicRepresentation(_ representation: consuming RawValue.AtomicRepresentation) -> Self
```

## Parameters

The storage representation for `Self` that’s used within atomic operations.
## Return Value

The newly decoded logical type `Self`.
## Discussion

This is not an atomic operation. This simply decodes the storage representation used in atomic operations back into the logical type for normal use, `Self`.