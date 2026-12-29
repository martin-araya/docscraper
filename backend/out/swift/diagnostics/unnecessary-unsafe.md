
# Unnecessary unsafe (UnnecessaryUnsafe)

## Overview

This warning is emitted when an `unsafe` marker appears on an expression that contains no unsafe operations. The marker may have been added preemptively or the unsafe operation it was needed for may no longer be considered unsafe.
This group is a subgroup of [Unnecessary effect markers (UnnecessaryEffectMarker)](https://docs.swift.org/latest/documentation/diagnostics/unnecessary-effect-marker).
## Example

Some APIs with ‘unsafe’ in their names are actually annotated with `@safe`. For example, invoking `Array.withUnsafeBytes(_:)` does not require an `unsafe` marker when `-strict-memory-safety` is specified:
```swift
func process(_ values: [UInt8]) {
  // warning: no unsafe operations occur within 'unsafe' expression
  unsafe values.withUnsafeBytes { _ in
    print("Processing \(values.count) bytes")
  }
}
```

The call to `withUnsafeBytes(_:)` by itself is safe and the closure body performs no unsafe operations, so the outer `unsafe` is unnecessary. The unsafe operation would be using the buffer’s pointer inside the closure, which can be acknowledged closer to the source of the unsafety.
## How to fix

Remove the `unsafe` marker from the outer expression. If a use inside the closure is the actually-unsafe operation, mark only that use:
```swift
func process(_ values: [UInt8]) {
  values.withUnsafeBytes { buffer in
    let first = unsafe buffer.first ?? 0
    print("First byte: \(first)")
  }
}
```

## Related Documentation

- [Unnecessary effect markers (UnnecessaryEffectMarker)](https://docs.swift.org/latest/documentation/diagnostics/unnecessary-effect-marker)
- [Strict memory safety (StrictMemorySafety)](https://docs.swift.org/latest/documentation/diagnostics/strict-memory-safety)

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