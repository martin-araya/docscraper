
# TestScopeProvider

The type of the test scope provider for this trait.
```swift
associatedtype TestScopeProvider : TestScoping = Never
```

## Discussion

The default type is `Never`, which can’t be instantiated. The [scopeProvider(for:testCase:)](https://docs.swift.org/latest/documentation/testing/trait/scopeprovider(for:testcase:)) method for any trait with `Never` as its test scope provider type must return `nil`, meaning that the trait doesn’t provide a custom scope for tests it’s applied to.
## Running code before and after a test or suite

- [TestScoping](https://docs.swift.org/latest/documentation/testing/testscoping)
- [scopeProvider(for:testCase:)](https://docs.swift.org/latest/documentation/testing/trait/scopeprovider(for:testcase:))
- [prepare(for:)](https://docs.swift.org/latest/documentation/testing/trait/prepare(for:))