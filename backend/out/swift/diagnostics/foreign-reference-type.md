
# Foreign reference types (ForeignReferenceType)

Warnings related to foreign reference types imported from C and C++.
## Overview

Swift imports C and C++ types annotated with `SWIFT_SHARED_REFERENCE` as *foreign reference types* (FRTs). Their memory is managed in a similar manner to native Swift classes: the compiler automatically inserts calls to retain and release operations that maintain an FRT’s reference count.
When a Swift program calls a foreign function returning an FRT, the compiler relies on ownership convention annotations to determine whether it needs to insert a retain call on behalf of the Swift program:
- `SWIFT_RETURNS_RETAINED` means the FRT is returned as an owned object (+1 reference count)
- `SWIFT_RETURNS_UNRETAINED` means the FRT is returned as an unowned object (+0 reference count)

Without these annotations, the compiler can generate code with a superfluous or missing retain call that leads to memory leaks and errors, so it emits the following warning:
```swift
warning: cannot infer ownership of foreign reference value returned by 'returnsFRT()'
```

## Fixing the warning

To address these warnings, you should add the appropriate annotation to your C or C++ function declaration:
```cpp
// Returns a retained (+1) object
SWIFT_RETURNS_RETAINED MyFRT* createObject();

// Returns an unretained (+0) object
SWIFT_RETURNS_UNRETAINED MyFRT* getExistingObject();
```

Objective-C and Objective-C++ methods can be similarly annotated:
```text
// Returns a retained (+1) object
- (MyFRT *)createObject SWIFT_RETURNS_RETAINED;

// Returns an unretained (+0) object
- (MyFRT *)getExistingObject SWIFT_RETURNS_UNRETAINED;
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