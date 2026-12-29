
# isIDSTrinaryOperator

A Boolean value indicating whether the scalar is an ideographic description character that determines how the three ideographic characters or ideographic description sequences that follow it are to be combined to form a single character.
```swift
var isIDSTrinaryOperator: Bool { get }
```

## Discussion

Ideographic description characters are technically printable characters, but advanced rendering engines may use them to approximate ideographs that are otherwise unrepresentable.
This property corresponds to the “IDS\_Trinary\_Operator” property in the [Unicode Standard](http://www.unicode.org/versions/latest/).