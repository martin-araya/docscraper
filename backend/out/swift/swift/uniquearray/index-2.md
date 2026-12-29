
# UniqueArray.Index

A type that represents a position in the array: an integer offset from the start.
```swift
typealias Index = Int
```

## Discussion

Valid indices consist of the position of every element and a “past the end” position that’s not valid for use as a subscript argument.