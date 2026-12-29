
# decodeAtomicOptionalRepresentation(\_:)

Recovers the logical atomic type `Self?` by destroying some `AtomicOptionalRepresentation` storage instance returned from an atomic operation on `Optional`.
```swift
static func decodeAtomicOptionalRepresentation(_ representation: consuming RawValue.AtomicOptionalRepresentation) -> Self?
```

## Parameters

The optional storage representation for `Self?` that’s used within atomic operations on `Optional`.
## Return Value

The newly decoded logical type `Self?`.
## Discussion

This is not an atomic operation. This simply decodes the storage representation used in atomic operations on `Optional` back into the logical type for normal use, `Self?`.