
# Name according to side-effects

Name functions and methods according to their side-effects.
## Overview

- Those without side-effects should read as noun phrases, e.g. `` x.distance(to: y) ``, `i.successor()`.
- Those with side-effects should read as imperative verb phrases, e.g., `print(x)`, `x.sort()`, `x.append(y)`.
- Name mutating/nonmutating method pairs consistently. A mutating method will often have a nonmutating variant with similar semantics, but that returns a new value rather than updating an instance in-place.

  - When the operation is naturally described by a verb, use the verb’s imperative for the mutating method and apply the “ed” or “ing” suffix to name its nonmutating counterpart.

```mermaid
block-beta
columns 2
  h_0["<b>Mutating</b>"]
  h_1["<b>Nonmutating</b>"]
  c_0_0["`x.sort()`"]
  c_0_1["`` z = x.sorted() ``"]
  c_1_0["`x.append(y)`"]
  c_1_1["`` z = x.appending(y) ``"]
```

| Mutating | Nonmutating |
|---|---|
| `x.sort()` | `` z = x.sorted() `` |
| `x.append(y)` | `` z = x.appending(y) `` |


    - Prefer to name the nonmutating variant using the verb’s past [participle](https://en.wikipedia.org/wiki/Participle) (usually appending “ed”):

```swift
/// Reverses `self` in-place.
mutating func reverse()

/// Returns a reversed copy of `self`.
func revers**ed**() -> Self
...
x.reverse()
let y = x.reversed()
```
    - When adding “ed” is not grammatical because the verb has a direct object, name the nonmutating variant using the verb’s present [participle](https://en.wikipedia.org/wiki/Participle), by appending “ing.”

```swift
/// Strips all the newlines from `self`
mutating func stripNewlines()

/// Returns a copy of `self` with all the newlines stripped.
func strip**ping**Newlines() -> String
...
s.stripNewlines()
let oneLine = t.strippingNewlines()
```
  - When the operation is naturally described by a noun, use the noun for the nonmutating method and apply the “form” prefix to name its mutating counterpart.

```mermaid
block-beta
columns 2
  h_0["<b>Nonmutating</b>"]
  h_1["<b>Mutating</b>"]
  c_0_0["`` x = y.union(z) ``"]
  c_0_1["`y.formUnion(z)`"]
  c_1_0["`` j = c.successor(i) ``"]
  c_1_1["`c.formSuccessor(&i)`"]
```

| Nonmutating | Mutating |
|---|---|
| `` x = y.union(z) `` | `y.formUnion(z)` |
| `` j = c.successor(i) `` | `c.formSuccessor(&i)` |


## Naming — Strive for Fluent Usage

- [Prefer grammatical English phrases](https://docs.swift.org/latest/documentation/apiguidelines/grammatical-phrases)
- [Begin factory method names with “make”](https://docs.swift.org/latest/documentation/apiguidelines/factory-methods)
- [Initializer and factory method first arguments](https://docs.swift.org/latest/documentation/apiguidelines/initializer-first-arguments)
- [Boolean methods read as assertions](https://docs.swift.org/latest/documentation/apiguidelines/boolean-assertions)
- [Protocols describing “what” read as nouns](https://docs.swift.org/latest/documentation/apiguidelines/protocol-nouns)
- [Protocols describing capability use suffixes](https://docs.swift.org/latest/documentation/apiguidelines/protocol-capability-suffixes)
- [Other names read as nouns](https://docs.swift.org/latest/documentation/apiguidelines/noun-names)