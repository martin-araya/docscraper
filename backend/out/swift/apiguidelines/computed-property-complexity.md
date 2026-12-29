
# Document computed property complexity

Document the complexity of any computed property that is not O(1).
## Overview

People often assume that property access involves no significant computation, because they have stored properties as a mental model. Be sure to alert them when that assumption may be violated.
## Conventions — General

- [Prefer methods and properties to free functions](https://docs.swift.org/latest/documentation/apiguidelines/methods-over-free-functions)
- [Follow case conventions](https://docs.swift.org/latest/documentation/apiguidelines/case-conventions)
- [Methods can share a base name](https://docs.swift.org/latest/documentation/apiguidelines/shared-base-names)