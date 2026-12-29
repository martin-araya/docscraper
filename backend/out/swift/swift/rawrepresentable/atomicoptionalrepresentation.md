
# RawRepresentable.AtomicOptionalRepresentation

The storage representation type that encodes to and decodes from `Optional<Self>` which is a suitable type when used in atomic operations on `Optional`.
```swift
typealias AtomicOptionalRepresentation = RawValue.AtomicOptionalRepresentation
```