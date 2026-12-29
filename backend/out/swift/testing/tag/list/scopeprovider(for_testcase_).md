
# scopeProvider(for:testCase:)

Get this trait’s scope provider for the specified test or test case.
```swift
func scopeProvider(for test: Test, testCase: Test.Case?) -> Never?
```

## Parameters

The test for which the testing library requests a scope provider.
The test case for which the testing library requests a scope provider, if any. When `test` represents a suite, the value of this argument is `nil`.
## Discussion

The testing library uses this implementation of [scopeProvider(for:testCase:)](https://docs.swift.org/latest/documentation/testing/trait/scopeprovider(for:testcase:)) when the trait type’s associated [TestScopeProvider](https://docs.swift.org/latest/documentation/testing/trait/testscopeprovider) type is `Never`.