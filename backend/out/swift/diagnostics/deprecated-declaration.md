
# Deprecated declaration warnings (DeprecatedDeclaration)

Warnings related to deprecated APIs that may be removed in future versions and should be replaced with more current alternatives.
## Overview

The `DeprecatedDeclaration` group covers the following warnings:
- Use of a function annotated with `` @available(<platform>, deprecated: <version>) ``

```swift
@available(iOS, deprecated: 10.0)
func oldFunction() {
  // This function is deprecated and should not be used.
}

oldFunction() // 'oldFunction()' is deprecated
```
- Use of a function annotated with `` @available(<platform>, deprecated: <version>, renamed: "<new name>") ``

```swift
@available(iOS, deprecated: 10.0, renamed: "newFunction")
func oldFunction() {
  // This function is deprecated and should not be used.
}

oldFunction() // 'oldFunction()' is deprecated: renamed to 'newFunction'
```
- Use of a type as an instance of a protocol when the type’s conformance to the protocol is marked as deprecated

```swift
struct S {}

protocol P {}

@available(*, deprecated)
extension S: P {}

func f(_ p: some P) {}

func test() {
  f(S()) // Conformance of 'S' to 'P' is deprecated
}
```
- When a protocol requirement has a default implementation marked as `deprecated` and the type conforming to the protocol doesn’t provide that requirement

```swift
protocol P {
  func f()
  func g()
}

extension P {
  @available(*, deprecated)
  func f() {}
  @available(*, deprecated, message: "write it yourself")
  func g() {}
}

struct S: P {} // deprecated default implementation is used to satisfy instance method 'f()' required by protocol 'P'
              // deprecated default implementation is used to satisfy instance method 'g()' required by protocol 'P': write it yourself
```
- When a protocol requirement has been deprecated

```swift
struct S: Hashable {
  var hashValue: Int { // 'Hashable.hashValue' is deprecated as a protocol requirement; conform type 'S' to 'Hashable' by implementing 'hash(into:)' instead
    ...
  }
}
final class C: Executor {
  func enqueue(_ job: __owned Job) {} // 'Executor.enqueue(Job)' is deprecated as a protocol requirement; conform type 'C' to 'Executor' by implementing 'func enqueue(ExecutorJob)' instead
}
```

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
- [Deprecated implementation-only imports (ImplementationOnlyDeprecated)](https://docs.swift.org/latest/documentation/diagnostics/implementation-only-deprecated)
- [Dynamic exclusivity (DynamicExclusivity)](https://docs.swift.org/latest/documentation/diagnostics/dynamic-exclusivity)
- [Embedded Swift language restrictions (EmbeddedRestrictions)](https://docs.swift.org/latest/documentation/diagnostics/embedded-restrictions)
- [Existential Types and Performance (ExistentialType)](https://docs.swift.org/latest/documentation/diagnostics/existential-type)
- [Explicit \`Sendable\` annotations on public type declarations (ExplicitSendable)](https://docs.swift.org/latest/documentation/diagnostics/explicit-sendable-annotations)