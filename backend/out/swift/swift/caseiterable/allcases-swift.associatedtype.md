
# AllCases

A type that can represent a collection of all values of this type.
```swift
associatedtype AllCases : Collection = [Self] where Self == Self.AllCases.Element
```

## Accessing Cases

- [allCases](https://docs.swift.org/latest/documentation/swift/caseiterable/allcases-swift.type.property)