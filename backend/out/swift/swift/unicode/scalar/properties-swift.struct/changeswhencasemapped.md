
# changesWhenCaseMapped

A Boolean value indicating whether the scalar may change when it undergoes case mapping.
```swift
var changesWhenCaseMapped: Bool { get }
```

## Discussion

This property is `true` whenever one or more of `changesWhenLowercased`, `changesWhenUppercased`, or `changesWhenTitlecased` are `true`.
This property corresponds to the “Changes\_When\_Casemapped” property in the [Unicode Standard](http://www.unicode.org/versions/latest/).