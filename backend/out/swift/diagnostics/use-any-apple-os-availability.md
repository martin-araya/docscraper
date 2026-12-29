
# Use anyAppleOS availability (UseAnyAppleOSAvailability)

An opt-in warning that suggests replacing a group of per-platform `@available` specifications with a single `anyAppleOS` specification when the platforms share the same introduced version.
## Overview

`anyAppleOS` is a meta-platform that covers all Apple platforms using unified versioning starting at 26.0. When a declaration is available on at least `macOS`, `iOS`, `tvOS`, and `watchOS` at the same introduced version, a single `anyAppleOS` specification expresses the same intent more concisely.
This warning is opt-in and disabled by default. Enable it with:
```swift
-Wwarning UseAnyAppleOSAvailability
```

or promote it to an error with `` -Werror UseAnyAppleOSAvailability ``.
## Examples

Short-form grouped availability:
```swift
@available(macOS 26, iOS 26, tvOS 26, watchOS 26, *)
func foo() {} // warning: use '@available(anyAppleOS 26, *)' instead of platform specific '@available' attributes with the same version

// Suggested replacement
@available(anyAppleOS 26, *)
func foo() {}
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