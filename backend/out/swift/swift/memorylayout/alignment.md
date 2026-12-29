
# alignment

The default memory alignment of `T`, in bytes.
```swift
static var alignment: Int { get }
```

## Discussion

Use the `alignment` property for a type when allocating memory using an unsafe pointer. This value is always positive.
## Accessing the Layout of a Type

- [size](https://docs.swift.org/latest/documentation/swift/memorylayout/size)
- [stride](https://docs.swift.org/latest/documentation/swift/memorylayout/stride)