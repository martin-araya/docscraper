
# isIDContinue

A Boolean value indicating whether the scalar is one which is recommended to be allowed to appear in a non-starting position in a programming language identifier.
```swift
var isIDContinue: Bool { get }
```

## Discussion

Applications that store identifiers in NFKC normalized form should instead use `isXIDContinue` to check whether a scalar is a valid identifier character.
This property corresponds to the “ID\_Continue” and the “Other\_ID\_Continue” properties in the [Unicode Standard](http://www.unicode.org/versions/latest/).