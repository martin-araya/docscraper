
# Diagnostic groups

Detailed explanations for various compiler diagnostics.
## Overview

Diagnostic groups collect some number of diagnostics together under a common group name. This allows for extra documentation to help explain relevant language concepts, as well as the ability to control the behavior of warnings in a more precise manner (when that group contains warnings):
- `` -Werror <group> `` - upgrades warnings in the specified group to errors
- `` -Wwarning <group> `` - indicates that warnings in the specified group should remain warnings, even if they were previously upgraded to errors

As a concrete example, to upgrade deprecated declaration warnings to errors:
```sh
-Werror DeprecatedDeclaration
```

Or upgrade all warnings except deprecated declaration to errors:
```sh
-warnings-as-errors -Wwarning DeprecatedDeclaration
```

## Groups with warnings

- [Add @preconcurrency import (AddPreconcurrencyImport)](https://docs.swift.org/latest/documentation/diagnostics/add-preconcurrency-import)
- [Always enabled availability domains (AlwaysAvailableDomain)](https://docs.swift.org/latest/documentation/diagnostics/always-available-domain)
- [Argument matching for trailing closures (TrailingClosureMatching)](https://docs.swift.org/latest/documentation/diagnostics/trailing-closure-matching)
- [Compilation caching (CompilationCaching)](https://docs.swift.org/latest/documentation/diagnostics/compilation-caching)
- [Conforming to \`StringInterpolationProtocol\` (StringInterpolationConformance)](https://docs.swift.org/latest/documentation/diagnostics/string-interpolation-conformance)
- [Deprecated declaration warnings (DeprecatedDeclaration)](https://docs.swift.org/latest/documentation/diagnostics/deprecated-declaration)
- [Deprecated implementation-only imports (ImplementationOnlyDeprecated)](https://docs.swift.org/latest/documentation/diagnostics/implementation-only-deprecated)
- [Dynamic exclusivity (DynamicExclusivity)](https://docs.swift.org/latest/documentation/diagnostics/dynamic-exclusivity)
- [Embedded Swift language restrictions (EmbeddedRestrictions)](https://docs.swift.org/latest/documentation/diagnostics/embedded-restrictions)
- [Existential Types and Performance (ExistentialType)](https://docs.swift.org/latest/documentation/diagnostics/existential-type)
- [Explicit \`Sendable\` annotations on public type declarations (ExplicitSendable)](https://docs.swift.org/latest/documentation/diagnostics/explicit-sendable-annotations)
- [Extraneous @preconcurrency imports (PreconcurrencyImport)](https://docs.swift.org/latest/documentation/diagnostics/preconcurrency-import)
- [Foreign reference types (ForeignReferenceType)](https://docs.swift.org/latest/documentation/diagnostics/foreign-reference-type)
- [Implicit Copy On Return (ReturnTypeImplicitCopy)](https://docs.swift.org/latest/documentation/diagnostics/return-type-implicit-copy)
- [Implicit strong captures of weak capture list items (ImplicitStrongCapture)](https://docs.swift.org/latest/documentation/diagnostics/implicit-strong-capture)
- [Imported Clang declaration warnings (ClangDeclarationImport)](https://docs.swift.org/latest/documentation/diagnostics/clang-declaration-import)
- [Inconsistent import access level (InconsistentImportAccess)](https://docs.swift.org/latest/documentation/diagnostics/inconsistent-import-access)
- [Isolated conformances (IsolatedConformances)](https://docs.swift.org/latest/documentation/diagnostics/isolated-conformances)
- [Language mode and tools version (ErrorInFutureSwiftVersion)](https://docs.swift.org/latest/documentation/diagnostics/error-in-future-swift-version)
- [Migrating away from experimental suppressed associated types (OldSuppressedAssociatedTypes)](https://docs.swift.org/latest/documentation/diagnostics/old-suppressed-associatedtypes)
- [Missing module version (ModuleVersionMissing)](https://docs.swift.org/latest/documentation/diagnostics/module-version-missing)
- [Module self-import (ModuleSelfImport)](https://docs.swift.org/latest/documentation/diagnostics/module-self-import)
- [OSLog module (OSLog)](https://docs.swift.org/latest/documentation/diagnostics/oslog)
- [Option obsoleted by module selectors (OptionObsoletedByModuleSelectors)](https://docs.swift.org/latest/documentation/diagnostics/option-obsoleted-by-module-selectors)
- [Result builder methods (ResultBuilderMethods)](https://docs.swift.org/latest/documentation/diagnostics/result-builder-methods)
- [SPI import ignored (SPIImportIgnored)](https://docs.swift.org/latest/documentation/diagnostics/spi-import-ignored)
- [Semantic copies (SemanticCopies)](https://docs.swift.org/latest/documentation/diagnostics/semantic-copies)
- [Strict language feature enablement (StrictLanguageFeatures)](https://docs.swift.org/latest/documentation/diagnostics/strict-language-features)
- [Strict memory safety (StrictMemorySafety)](https://docs.swift.org/latest/documentation/diagnostics/strict-memory-safety)
- [Unavailable Sendable conformance (UnavailableSendableConformance)](https://docs.swift.org/latest/documentation/diagnostics/unavailable-sendable-conformance)
- [Unknown warning group (UnknownWarningGroup)](https://docs.swift.org/latest/documentation/diagnostics/unknown-warning-group)
- [Unnecessary effect markers (UnnecessaryEffectMarker)](https://docs.swift.org/latest/documentation/diagnostics/unnecessary-effect-marker)
- [Unnecessary unsafe (UnnecessaryUnsafe)](https://docs.swift.org/latest/documentation/diagnostics/unnecessary-unsafe)
- [Unsupported scoped import (UnsupportedScopedImport)](https://docs.swift.org/latest/documentation/diagnostics/unsupported-scoped-import)
- [Untyped throws (UntypedThrows)](https://docs.swift.org/latest/documentation/diagnostics/untyped-throws)
- [Unused import access level (UnusedImportAccess)](https://docs.swift.org/latest/documentation/diagnostics/unused-import-access)
- [Unused throwing unstructured task creation (NoUseUnstructuredThrowingTask)](https://docs.swift.org/latest/documentation/diagnostics/no-use-throwing-unstructured-task)
- [Unused values (NoUsage)](https://docs.swift.org/latest/documentation/diagnostics/no-usage)
- [Use anyAppleOS availability (UseAnyAppleOSAvailability)](https://docs.swift.org/latest/documentation/diagnostics/use-any-apple-os-availability)
- [Useless availability check (UselessAvailabilityCheck)](https://docs.swift.org/latest/documentation/diagnostics/useless-availability-check)
- [Useless conditional statement (UselessConditionalStatement)](https://docs.swift.org/latest/documentation/diagnostics/useless-conditional-statement)
- [Variable never mutated (VariableNeverMutated)](https://docs.swift.org/latest/documentation/diagnostics/variable-never-mutated)

## See Also

- [Upcoming language features](https://docs.swift.org/latest/documentation/diagnostics/upcoming-language-features)