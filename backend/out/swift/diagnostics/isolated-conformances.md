
# Isolated conformances (IsolatedConformances)

## Overview

Using an isolated conformance from outside the actor can cause data races in your program. Resolve these errors by only using isolated conformances within the actor.
A protocol conformance can be isolated to a specific global actor, meaning that the conformance can only be used by code running on that actor. Isolated conformances are expressed by specifying the global actor on the conformance itself:
```swift
protocol P {
  func f()
}

@MainActor
class MyType: @MainActor P {
  /*@MainActor*/ func f() {
    // must be called on the main actor
  }
}
```

Swift will produce diagnostics if the conformance is directly accessed in code that isn’t guaranteed to execute in the same global actor. For example:
```swift
func acceptP<T: P>(_ value: T) { }

/*nonisolated*/ func useIsolatedConformance(myType: MyType) {
  acceptP(myType) // error: main actor-isolated conformance of 'MyType' to 'P' cannot be used in nonisolated context
}
```

To address this issue, mark the code as having the same global actor as the conformance it is trying to use. In this case, mark `useIsolatedConformance` as `@MainActor` so that the code is guaranteed to execute on the main actor.
An isolated conformance cannot be used together with a `Sendable` requirement, because doing so would allow the conformance to cross isolation boundaries and be used from outside the global actor. For example:
```swift
func acceptSendableP<T: P & Sendable>(_ value: T) { }

@MainActor func useIsolatedConformanceOnMainActor(myType: MyType) {
  acceptSendableP(myType) // error: main-actor-isolated conformance of 'MyType' to 'P' cannot satisfy conformance requirement for 'Sendable' type parameter 'T'
}
```

These errors can be addressed by either making the conformance itself `nonisolated` or making the generic function not require `Sendable`.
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