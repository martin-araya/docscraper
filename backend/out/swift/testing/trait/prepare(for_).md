
# prepare(for:)

Prepare to run the test that has this trait.
```swift
func prepare(for test: Test) async throws
```

## Parameters

The test that has this trait.
## Discussion

Any error that prevents the test from running. If an error is thrown from this method, the test is skipped and the error is recorded as an [Issue](https://docs.swift.org/latest/documentation/testing/issue).
The testing library calls this method after it discovers all tests and their traits, and before it begins to run any tests. Use this method to prepare necessary internal state, or to determine whether the test should run.
The default implementation of this method does nothing.
## Running code before and after a test or suite

- [TestScoping](https://docs.swift.org/latest/documentation/testing/testscoping)
- [scopeProvider(for:testCase:)](https://docs.swift.org/latest/documentation/testing/trait/scopeprovider(for:testcase:))
- [TestScopeProvider](https://docs.swift.org/latest/documentation/testing/trait/testscopeprovider)