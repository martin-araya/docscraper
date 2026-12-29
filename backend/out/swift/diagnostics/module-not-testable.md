
# Module not testable (ModuleNotTestable)

## Overview

Modules imported using `` @testable import `` must have been compiled using the `-enable-testing` compiler flag.
`` @testable import `` allows clients of a module to access `internal` API when writing tests. A `` @testable import `` will report an error if the imported module was not compiled with the `-enable-testing` compiler flag. Use of `-enable-testing` is recommended only in debug builds or other builds not intended for production use.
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