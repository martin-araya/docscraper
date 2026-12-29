
# UTF8Span.UnicodeScalarIterator

Iterate the `Unicode.Scalar`s contents of a `UTF8Span`.
```swift
@frozen struct UnicodeScalarIterator
```

## Overview

```swift
func printScalarValues(_ string: borrowing String) {
    var iterator = string.utf8Span.makeUnicodeScalarIterator()
    while let scalar = iterator.next() {
        print(scalar.escaped(asASCII: true))
    }
}

let string = "A🎉"
printScalarValues(string)
// Prints "A"
// Prints "\u{0001F389}"
```

## Conforms To

[BitwiseCopyable](https://docs.swift.org/latest/documentation/swift/bitwisecopyable)