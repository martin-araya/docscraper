
# subscript(\_:)

Accesses the bytes in the specified memory region.
```swift
subscript(bounds: Range<Int>) -> SubSequence { get nonmutating set }
```

## Parameters

The range of byte offsets to access. The upper and lower bounds of the range must be in the range `0...count`.