
# Standard Library

Browse the essential types provided by Swift’s standard library.
## Overview

The Swift standard library defines a base layer of functionality for writing Swift programs, including:
- Fundamental data types such as [Int](https://docs.swift.org/latest/documentation/swift/int), [Double](https://docs.swift.org/latest/documentation/swift/double), and [String](https://docs.swift.org/latest/documentation/swift/string)
- Common data structures such as [Array](https://docs.swift.org/latest/documentation/swift/array), [Dictionary](https://docs.swift.org/latest/documentation/swift/dictionary), and [Set](https://docs.swift.org/latest/documentation/swift/set)
- Global functions such as [print(\_:separator:terminator:)](https://docs.swift.org/latest/documentation/swift/print(_:separator:terminator:)) and [abs(\_:)](https://docs.swift.org/latest/documentation/swift/abs(_:))
- Protocols, such as [Collection](https://docs.swift.org/latest/documentation/swift/collection) and [Equatable](https://docs.swift.org/latest/documentation/swift/equatable), that describe common abstractions, customize operations, or replace boilerplate code

```swift
var interestingNumbers = [
    "primes": [2, 3, 5, 7, 11, 13, 17],
    "triangular": [1, 3, 6, 10, 15, 21, 28],
    "hexagonal": [1, 6, 15, 28, 45, 66, 91]
]

for key in interestingNumbers.keys {
    interestingNumbers[key]?.sort(by: >)
}

print(interestingNumbers["primes"]!)
// Prints "[17, 13, 11, 7, 5, 3, 2]"
```

Experiment with Swift standard library types and learn high-level concepts using visualizations and practical examples. Learn how the Swift standard library uses protocols and generics to express powerful constraints. Download the playground below to get started.
[Swift Standard Library.playground](https://developer.apple.com/sample-code/swift/downloads/standard-library.zip)