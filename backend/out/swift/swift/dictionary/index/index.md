
# Dictionary.Index

The position of a key-value pair in a dictionary.
```swift
@frozen struct Index
```

## Overview

Dictionary has two subscripting interfaces:
1. Subscripting with a key, yielding an optional value:

```swift
v = d[k]!
```
2. Subscripting with an index, yielding a key-value pair:

```swift
(k, v) = d[i]
```

## Conforms To

[Comparable](https://docs.swift.org/latest/documentation/swift/comparable) · [Equatable](https://docs.swift.org/latest/documentation/swift/equatable) · [Hashable](https://docs.swift.org/latest/documentation/swift/hashable) · [Sendable](https://docs.swift.org/latest/documentation/swift/sendable) · [SendableMetatype](https://docs.swift.org/latest/documentation/swift/sendablemetatype)
## Supporting Types

- [Dictionary.Keys](https://docs.swift.org/latest/documentation/swift/dictionary/keys-swift.struct)
- [Dictionary.Values](https://docs.swift.org/latest/documentation/swift/dictionary/values-swift.struct)
- [Dictionary.Iterator](https://docs.swift.org/latest/documentation/swift/dictionary/iterator)
- [Dictionary.Element](https://docs.swift.org/latest/documentation/swift/dictionary/element)