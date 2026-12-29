
# ExpressibleByNilLiteral

A type that can be initialized using the nil literal, `nil`.
```swift
protocol ExpressibleByNilLiteral : ~Copyable, ~Escapable
```

## Overview

`nil` has a specific meaning in Swift—the absence of a value. Only the `Optional` type conforms to `ExpressibleByNilLiteral`. `ExpressibleByNilLiteral` conformance for types that use `nil` for other purposes is discouraged.
## Inherited By

[CxxOptional](https://docs.swift.org/latest/documentation/cxx/cxxoptional)
## Conforming Types

[Optional](https://docs.swift.org/latest/documentation/swift/optional)
## Value Literals

- [ExpressibleByIntegerLiteral](https://docs.swift.org/latest/documentation/swift/expressiblebyintegerliteral)
- [ExpressibleByFloatLiteral](https://docs.swift.org/latest/documentation/swift/expressiblebyfloatliteral)
- [ExpressibleByBooleanLiteral](https://docs.swift.org/latest/documentation/swift/expressiblebybooleanliteral)
- [StaticBigInt](https://docs.swift.org/latest/documentation/swift/staticbigint)