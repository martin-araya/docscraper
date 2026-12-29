
# capacity

The actual number of elements that can be stored in this object.
```swift
final var capacity: Int { get }
```

## Discussion

This header may be nontrivial to compute; it is usually a good idea to store this information in the “header” area when an instance is created.