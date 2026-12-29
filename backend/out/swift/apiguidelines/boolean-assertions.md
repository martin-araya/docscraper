
# Boolean methods read as assertions

Uses of Boolean methods and properties should read as assertions about the receiver when the use is nonmutating.
## Overview

For example: `x.isEmpty`, `line1.intersects(line2)`.
## Naming — Strive for Fluent Usage

- [Prefer grammatical English phrases](https://docs.swift.org/latest/documentation/apiguidelines/grammatical-phrases)
- [Begin factory method names with “make”](https://docs.swift.org/latest/documentation/apiguidelines/factory-methods)
- [Initializer and factory method first arguments](https://docs.swift.org/latest/documentation/apiguidelines/initializer-first-arguments)
- [Name according to side-effects](https://docs.swift.org/latest/documentation/apiguidelines/side-effect-naming)
- [Protocols describing “what” read as nouns](https://docs.swift.org/latest/documentation/apiguidelines/protocol-nouns)
- [Protocols describing capability use suffixes](https://docs.swift.org/latest/documentation/apiguidelines/protocol-capability-suffixes)
- [Other names read as nouns](https://docs.swift.org/latest/documentation/apiguidelines/noun-names)