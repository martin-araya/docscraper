
# rawValue

The corresponding value of the raw type.
```swift
var rawValue: RawValue { get }
```

## Discussion

A new instance initialized with `rawValue` will be equivalent to this instance. For example:
```swift
enum PaperSize: String {
    case A4, A5, Letter, Legal
}

let selectedSize = PaperSize.Letter
print(selectedSize.rawValue)
// Prints "Letter"

print(selectedSize == PaperSize(rawValue: selectedSize.rawValue)!)
// Prints "true"
```

## Accessing the Raw Value

- [RawValue](https://docs.swift.org/latest/documentation/swift/rawrepresentable/rawvalue-swift.associatedtype)