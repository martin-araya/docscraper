
# checkForASCII()

Do a scan checking for whether the contents are all-ASCII.
```swift
@lifetime(self: copy self) mutating func checkForASCII() -> Bool
```

## Discussion

Updates the `isKnownASCII` bit if contents are all-ASCII.
O(n)