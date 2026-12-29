
# isUnifiedIdeograph

A Boolean value indicating whether the scalar is one of the unified CJK ideographs in the Unicode Standard.
```swift
var isUnifiedIdeograph: Bool { get }
```

## Discussion

This property is false for CJK punctuation and symbols, as well as for compatibility ideographs (which canonically decompose to unified ideographs).
This property corresponds to the “Unified\_Ideograph” property in the [Unicode Standard](http://www.unicode.org/versions/latest/).