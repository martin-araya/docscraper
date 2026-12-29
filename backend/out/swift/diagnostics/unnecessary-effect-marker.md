
# Unnecessary effect markers (UnnecessaryEffectMarker)

## Overview

These warnings are emitted when an effect marker — `try`, `await`, or `unsafe` — appears on an expression that contains no operation requiring it. The marker may have been added preemptively, the operation it was needed for may have been removed, or the resolved expression may not contain the operation that was expected to carry the effect.
The `UnnecessaryEffectMarker` group covers:
- `try` on an expression that calls no throwing functions
- `await` on an expression that performs no `async` operations
- `unsafe` on an expression that contains no unsafe operations
- `unsafe` on a `for`-`in` loop whose `Sequence` has a safe conformance

## Example

```swift
func greet(_ name: String) {
  print("Hello, \(name)")  // not throwing, not async, not unsafe
}

func caller() async throws {
  try greet("Ada")    // warning: no calls to throwing functions occur within 'try' expression
  await greet("Ada")  // warning: no 'async' operations occur within 'await' expression
  unsafe greet("Ada") // warning: no unsafe operations occur within 'unsafe' expression
}
```

## How to fix

Remove the marker:
```swift
func caller() async throws {
  greet("Ada")
}
```

## Related Documentation

- [Unnecessary unsafe (UnnecessaryUnsafe)](https://docs.swift.org/latest/documentation/diagnostics/unnecessary-unsafe)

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