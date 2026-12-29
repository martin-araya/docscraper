
# Prefer methods and properties to free functions

Prefer methods and properties to free functions.
## Overview

Free functions are used only in special cases:
1. When there’s no obvious `self`:

```swift
min(x, y, z)
```
2. When the function is an unconstrained generic:

```swift
print(x)
```
3. When function syntax is part of the established domain notation:

```swift
sin(x)
```

## Conventions — General

- [Document computed property complexity](https://docs.swift.org/latest/documentation/apiguidelines/computed-property-complexity)
- [Follow case conventions](https://docs.swift.org/latest/documentation/apiguidelines/case-conventions)
- [Methods can share a base name](https://docs.swift.org/latest/documentation/apiguidelines/shared-base-names)