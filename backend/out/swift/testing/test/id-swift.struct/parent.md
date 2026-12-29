
# parent

The ID of the parent test.
```swift
var parent: ID? { get }
```

## Discussion

If this test’s ID has no parent (i.e. the test is at the root of a test graph), the value of this property is `nil`.