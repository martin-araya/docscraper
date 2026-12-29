
# Performance Hints (PerformanceHints)

## Overview

The `PerformanceHints` diagnostic group provides opt-in guidance for identifying language constructs and code patterns that carry non-obvious runtime performance costs. The diagnostics are intended to help developers writing performance-critical code make informed decisions about the abstractions they use and to surface hidden costs that may not be apparent from the source code alone to a non-expert Swift programmer.
This diagnostic group is **off by default**. It can be enabled as warnings with `` -Wwarning PerformanceHints ``, or escalated to errors with `` -Werror PerformanceHints ``.
## Sub-groups

The `PerformanceHints` group contains the following sub-groups, each of which can also be enabled or controlled independently:
- [Existential Types and Performance (ExistentialType)](https://docs.swift.org/latest/documentation/diagnostics/existential-type): Warns on use of existential types (`` any Protocol ``), which incur heap allocation, reference counting, exclusivity enforcement, and dynamic dispatch overhead.
- [Implicit Copy On Return (ReturnTypeImplicitCopy)](https://docs.swift.org/latest/documentation/diagnostics/return-type-implicit-copy): Warns when functions or closures return `Array` or `Dictionary` values, which leads to implicit heap-allocated copies of the collections.
- [Untyped throws (UntypedThrows)](https://docs.swift.org/latest/documentation/diagnostics/untyped-throws): Warns on untyped `throws` declarations, where the use of `` any Error `` incurs a heap allocation on each `throw`.

For example, to enable only the `UntypedThrows` checks as warnings:
```swift
-Wwarning UntypedThrows
```

Or to enable all performance hints as errors but keep `UntypedThrows` as a warning:
```swift
-Werror PerformanceHints -Wwarning UntypedThrows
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
- [Deprecated declaration warnings (DeprecatedDeclaration)](https://docs.swift.org/latest/documentation/diagnostics/deprecated-declaration)
- [Deprecated implementation-only imports (ImplementationOnlyDeprecated)](https://docs.swift.org/latest/documentation/diagnostics/implementation-only-deprecated)
- [Dynamic exclusivity (DynamicExclusivity)](https://docs.swift.org/latest/documentation/diagnostics/dynamic-exclusivity)
- [Embedded Swift language restrictions (EmbeddedRestrictions)](https://docs.swift.org/latest/documentation/diagnostics/embedded-restrictions)
- [Existential Types and Performance (ExistentialType)](https://docs.swift.org/latest/documentation/diagnostics/existential-type)