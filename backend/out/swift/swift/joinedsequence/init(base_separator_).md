
# init(base:separator:)

Creates an iterator that presents the elements of the sequences traversed by `base`, concatenated using `separator`.
```swift
init<Separator>(base: Base, separator: Separator) where Separator : Sequence, Separator.Element == Base.Element.Element
```

## Discussion

O(`separator.count`).