
# Implicit strong captures of weak capture list items (ImplicitStrongCapture)

## Overview

When you use a `weak` or `unowned` capture list item in a closure, but that object is implicitly captured as a strong reference in an outer escaping closure, the compiler emits a warning. This warning highlights cases that can cause unexpected reference cycles or unintended object lifetime extension.
For example, consider a hypothetical `DataService` class that uses a callback-based API to fetch data from the network, store the response model into a cache, and finally notify clients of an update:
```swift
final class DataService: Sendable {
  func fetchData(using cache: Cache) {
    networkService.fetch { responseData in
      let result = DataModel(responseData)
      cache.store(result) { [weak self] in
        self?.notifyClients(with: result)
      }
    }
  }
}
```

Here, `self` might appear to be weakly retained during the call to `fetch`, since it’s only captured weakly in the inner closure. However, the presence of the capture list item causes the outer closure to capture a strong reference to `self`. To highlight this, the compiler emits a warning noting the ownership mismatch:
```swift
| final class DataService: Sendable {
|   func fetchData(using cache: Cache) {
|     networkService.fetch { responseData in
|                          |- note: 'self' implicitly strongly captured here
|                          `- note: add 'self' as a capture list item to silence
|       let result = DataModel(responseData)
|       cache.store(result) { [weak self] in
|                                   |- warning: 'weak' ownership of capture 'self' differs from implicitly-captured strong reference in outer scope
|                                   `- note: explicitly assign the capture list item to silence
|         self?.notifyClients(with: result)
|       }
```

To resolve the warning, add an explicit capture list item to the outer closure specifying the intended ownership. You can also silence the warning by explicitly assigning a value to the inner closure’s capture list item (e.g. `` [weak x = x] ``).
## See Also

- [@dynamicCallable implementation requirements (DynamicCallable)](https://docs.swift.org/latest/documentation/diagnostics/dynamic-callable-requirements)
- [Add @preconcurrency import (AddPreconcurrencyImport)](https://docs.swift.org/latest/documentation/diagnostics/add-preconcurrency-import)
- [Always enabled availability domains (AlwaysAvailableDomain)](https://docs.swift.org/latest/documentation/diagnostics/always-available-domain)
- [Argument matching for trailing closures (TrailingClosureMatching)](https://docs.swift.org/latest/documentation/diagnostics/trailing-closure-matching)
- [Calling a mutating async actor-isolated method (ActorIsolatedMutatingAsync)](https://docs.swift.org/latest/documentation/diagnostics/actor-isolated-mutating-async)
- [Calling an actor-isolated method from a synchronous nonisolated context (ActorIsolatedCall)](https://docs.swift.org/latest/documentation/diagnostics/actor-isolated-call)
- [Captures in a \`@Sendable\` closure (SendableClosureCaptures)](https://docs.swift.org/latest/documentation/diagnostics/sendable-closure-captures)
- [Compilation caching (CompilationCaching)](https://docs.swift.org/latest/documentation/diagnostics/compilation-caching)
- [Conforming to \`StringInterpolationProtocol\` (StringInterpolationConformance)](https://docs.swift.org/latest/documentation/diagnostics/string-interpolation-conformance)
- [Conversion from \`@isolated(any)\` function type to synchronous function type (ConversionFromIsolatedAnyToSynchronous)](https://docs.swift.org/latest/documentation/diagnostics/conversion-from-isolated-any-to-synchronous)
- [Deprecated declaration warnings (DeprecatedDeclaration)](https://docs.swift.org/latest/documentation/diagnostics/deprecated-declaration)
- [Deprecated implementation-only imports (ImplementationOnlyDeprecated)](https://docs.swift.org/latest/documentation/diagnostics/implementation-only-deprecated)
- [Dynamic exclusivity (DynamicExclusivity)](https://docs.swift.org/latest/documentation/diagnostics/dynamic-exclusivity)
- [Embedded Swift language restrictions (EmbeddedRestrictions)](https://docs.swift.org/latest/documentation/diagnostics/embedded-restrictions)
- [Existential Types and Performance (ExistentialType)](https://docs.swift.org/latest/documentation/diagnostics/existential-type)