
# init(base:separator:)

Creates an iterator that presents the elements of `base` sequences concatenated using `separator`.
```swift
init<Separator>(base: Base.Iterator, separator: Separator) where Separator : Sequence, Separator.Element == Base.Element.Element
```

## Discussion

O(`separator.count`).