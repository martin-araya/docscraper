
# subscript(\_:)

Accesses the code unit at the given position.
```swift
subscript(i: Index) -> UTF8.CodeUnit { get }
```

## Parameters

A valid index of the view. `i` must be less than the view’s end index.
## Overview

The following example uses the subscript to print the value of a string’s first UTF-8 code unit.
```swift
let greeting = "Hello, friend!"
let i = greeting.utf8.startIndex
print("First character's UTF-8 code unit: \(greeting.utf8[i])")
// Prints "First character's UTF-8 code unit: 72"
```