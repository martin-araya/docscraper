
# next()

Advances to the next element and returns it, or `nil` if no next element exists.
```swift
mutating func next() -> Base.Element?
```

## Discussion

Once `nil` has been returned, all subsequent calls return `nil`.
`next()` has not been applied to a copy of `self` since the copy was made.