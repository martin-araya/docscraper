
# titlecaseMapping

The titlecase mapping of the scalar.
```swift
var titlecaseMapping: String { get }
```

## Discussion

This property is a `String`, not a `Unicode.Scalar` or `Character`, because some mappings may transform a scalar into multiple scalars or graphemes. For example, the ligature “ﬁ” (U+FB01 LATIN SMALL LIGATURE FI) becomes “Fi” (U+0046 LATIN CAPITAL LETTER F, U+0069 LATIN SMALL LETTER I) when converted to titlecase.
This property corresponds to the “Titlecase\_Mapping” property in the [Unicode Standard](http://www.unicode.org/versions/latest/).