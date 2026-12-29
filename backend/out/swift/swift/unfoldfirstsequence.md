
# UnfoldFirstSequence

The return type of `sequence(first:next:)`.
```swift
typealias UnfoldFirstSequence<T> = UnfoldSequence<T, (T?, Bool)>
```