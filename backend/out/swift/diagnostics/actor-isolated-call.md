
# Calling an actor-isolated method from a synchronous nonisolated context (ActorIsolatedCall)

## Overview

Accessing actor-isolated state from outside the actor can cause data races in your program. Resolve this error by calling actor-isolated functions on the actor.
Calls to actor-isolated methods from outside the actor must be done asynchronously. Otherwise, access to actor state can happen concurrently and lead to data races. These rules also apply to global actors like the main actor.
For example:
```swift
@MainActor
class MyModel {
  func update() { ... }
}

func runUpdate(model: MyModel) {
  model.update()
}
```

Building the above code produces an error about calling a main actor isolated method from outside the actor:
```swift
| func runUpdate(model: MyModel) {
|   model.update()
|         `- error: call to main actor-isolated instance method 'update()' in a synchronous nonisolated context
| }
```

The `runUpdate` function doesn’t specify any actor isolation, so it is `nonisolated` by default. `nonisolated` methods can be called from any concurrency domain. To prevent data races, `nonisolated` methods cannot access actor isolated state in their implementation. If `runUpdate` is called from off the main actor, calling `model.update()` could mutate main actor state at the same time as another task running on the main actor.
To resolve the error, `runUpdate` has to make sure the call to `model.update()` is on the main actor. One way to do that is to add main actor isolation to the `runUpdate` function:
```swift
@MainActor
func runUpdate(model: MyModel) {
  model.update()
}
```

Alternatively, if the `runUpdate` function is meant to be called from arbitrary concurrent contexts, create a task isolated to the main actor to call `model.update()`:
```swift
func runUpdate(model: MyModel) {
  Task { @MainActor in
    model.update()
  }
}
```

## See Also

- [@dynamicCallable implementation requirements (DynamicCallable)](https://docs.swift.org/latest/documentation/diagnostics/dynamic-callable-requirements)
- [Add @preconcurrency import (AddPreconcurrencyImport)](https://docs.swift.org/latest/documentation/diagnostics/add-preconcurrency-import)
- [Always enabled availability domains (AlwaysAvailableDomain)](https://docs.swift.org/latest/documentation/diagnostics/always-available-domain)
- [Argument matching for trailing closures (TrailingClosureMatching)](https://docs.swift.org/latest/documentation/diagnostics/trailing-closure-matching)
- [Calling a mutating async actor-isolated method (ActorIsolatedMutatingAsync)](https://docs.swift.org/latest/documentation/diagnostics/actor-isolated-mutating-async)
- [Captures in a \`@Sendable\` closure (SendableClosureCaptures)](https://docs.swift.org/latest/documentation/diagnostics/sendable-closure-captures)
- [Compilation caching (CompilationCaching)](https://docs.swift.org/latest/documentation/diagnostics/compilation-caching)
- [Conforming to \`StringInterpolationProtocol\` (StringInterpolationConformance)](https://docs.swift.org/latest/documentation/diagnostics/string-interpolation-conformance)
- [Conversion from \`@isolated(any)\` function type to synchronous function type (ConversionFromIsolatedAnyToSynchronous)](https://docs.swift.org/latest/documentation/diagnostics/conversion-from-isolated-any-to-synchronous)
- [Deprecated declaration warnings (DeprecatedDeclaration)](https://docs.swift.org/latest/documentation/diagnostics/deprecated-declaration)
- [Deprecated implementation-only imports (ImplementationOnlyDeprecated)](https://docs.swift.org/latest/documentation/diagnostics/implementation-only-deprecated)
- [Dynamic exclusivity (DynamicExclusivity)](https://docs.swift.org/latest/documentation/diagnostics/dynamic-exclusivity)
- [Embedded Swift language restrictions (EmbeddedRestrictions)](https://docs.swift.org/latest/documentation/diagnostics/embedded-restrictions)
- [Existential Types and Performance (ExistentialType)](https://docs.swift.org/latest/documentation/diagnostics/existential-type)
- [Explicit \`Sendable\` annotations on public type declarations (ExplicitSendable)](https://docs.swift.org/latest/documentation/diagnostics/explicit-sendable-annotations)