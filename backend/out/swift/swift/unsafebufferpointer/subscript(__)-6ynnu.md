
# subscript(\_:)

Accesses a contiguous subrange of the buffer’s elements.
```swift
subscript(bounds: Range<Int>) -> Slice<UnsafeBufferPointer<Element>> { get }
```

## Parameters

A range of the buffer’s indices. The bounds of the range must be valid indices of the buffer.
## Overview

The accessed slice uses the same indices for the same elements as the original buffer uses. Always use the slice’s `startIndex` property instead of assuming that its indices start at a particular value.
This example demonstrates getting a slice from a buffer of strings, finding the index of one of the strings in the slice, and then using that index in the original buffer.
```swift
let streets = ["Adams", "Bryant", "Channing", "Douglas", "Evarts"]
streets.withUnsafeBufferPointer { buffer in
    let streetSlice = buffer[2..<buffer.endIndex]
    print(Array(streetSlice))
    // Prints "["Channing", "Douglas", "Evarts"]"
    let index = streetSlice.firstIndex(of: "Evarts")    // 4
    print(buffer[index!])
    // Prints "Evarts"
}
```

Bounds checks for `bounds` are performed only in debug mode.