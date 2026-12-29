
# bitCast(\_:to:)

Returns the bits of the given instance, interpreted as having the specified type.
```swift
func bitCast<T, U>(_ original: T, to type: U.Type) -> U where T : ConvertibleToBytes, U : ConvertibleFromBytes
```

## Parameters

The instance to cast to `type`.
The type to cast `original` to.
## Return Value

A new instance of type `U`, cast from `original`.
## Discussion

`T` and `U` must have the same-sized memory representation. If they don’t, this function will trap.
## Safe Access to Raw Bytes

- [FullyInhabited](https://docs.swift.org/latest/documentation/swift/fullyinhabited)
- [ConvertibleFromBytes](https://docs.swift.org/latest/documentation/swift/convertiblefrombytes)
- [ConvertibleToBytes](https://docs.swift.org/latest/documentation/swift/convertibletobytes)
- [ByteOrder](https://docs.swift.org/latest/documentation/swift/byteorder)