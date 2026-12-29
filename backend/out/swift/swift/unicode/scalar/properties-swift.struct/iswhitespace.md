
# isWhitespace

A Boolean value indicating whether the scalar is a whitespace character.
```swift
var isWhitespace: Bool { get }
```

## Discussion

This property is `true` for scalars that are spaces, separator characters, and other control characters that should be treated as whitespace for the purposes of parsing text elements.
This property corresponds to the “White\_Space” property in the [Unicode Standard](http://www.unicode.org/versions/latest/).