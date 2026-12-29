
# attachableValue

The value of this attachment.
```swift
var attachableValue: AttachableValue.Wrapped { get }
```

## Discussion

When the attachable value’s type conforms to [AttachableWrapper](https://docs.swift.org/latest/documentation/testing/attachablewrapper), the value of this property equals the wrapper’s underlying attachable value. To access the attachable value as an instance of `T` (where `T` conforms to [AttachableWrapper](https://docs.swift.org/latest/documentation/testing/attachablewrapper)), specify the type explicitly:
```swift
let attachableValue = attachment.attachableValue as T
```