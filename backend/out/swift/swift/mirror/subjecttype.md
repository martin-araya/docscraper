
# subjectType

The static type of the subject being reflected.
```swift
let subjectType: Any.Type
```

## Discussion

This type may differ from the subject’s dynamic type when this mirror is the `superclassMirror` of another mirror.