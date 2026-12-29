
# CollectionDifference.Change.insert(offset:element:associatedWith:)

An insertion.
```swift
case insert(offset: Int, element: ChangeElement, associatedWith: Int?)
```

## Discussion

The `offset` value is the offset of the inserted element in the final state of the collection after the difference is fully applied. A non-`nil` `associatedWith` value is the offset of the complementary change.