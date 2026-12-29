
# inverted

The inverse of this anchor, which matches at every position that this anchor does not.
```swift
var inverted: Anchor { get }
```

## Discussion

For the [wordBoundary](https://docs.swift.org/latest/documentation/regexbuilder/anchor/wordboundary) and [textSegmentBoundary](https://docs.swift.org/latest/documentation/regexbuilder/anchor/textsegmentboundary) anchors, the inverted version corresponds to `\B` and `\Y`, respectively.