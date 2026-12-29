
# Initializer and factory method first arguments

The first argument to initializer and factory method calls should not form a phrase starting with the base name.
## Overview

For example: `` x.makeWidget(cogCount: 47) ``.
For more on factory methods, see [Factory method pattern](https://en.wikipedia.org/wiki/Factory_method_pattern).
✅ For example, the first arguments to these calls do not read as part of the same phrase as the base name:
```swift
let foreground = **Color**(red: 32, green: 64, blue: 128)
let newPart = **factory.makeWidget**(gears: 42, spindles: 14)
let ref = **Link**(target: destination)
```

⛔ In the following, the API author has tried to create grammatical continuity with the first argument.
```swift
let foreground = **Color(havingRGBValuesRed: 32, green: 64, andBlue: 128)**
let newPart = **factory.makeWidget(havingGearCount: 42, andSpindleCount: 14)**
let ref = **Link(to: destination)**
```

In practice, this guideline along with those for argument labels (see [Omit labels for indistinguishable arguments](https://docs.swift.org/latest/documentation/apiguidelines/indistinguishable-arguments)) means the first argument will have a label unless the call is performing a [Omit first label for value-preserving type conversions](https://docs.swift.org/latest/documentation/apiguidelines/value-preserving-conversions).
```swift
let rgbForeground = RGBColor(cmykForeground)
```

## Naming — Strive for Fluent Usage

- [Prefer grammatical English phrases](https://docs.swift.org/latest/documentation/apiguidelines/grammatical-phrases)
- [Begin factory method names with “make”](https://docs.swift.org/latest/documentation/apiguidelines/factory-methods)
- [Name according to side-effects](https://docs.swift.org/latest/documentation/apiguidelines/side-effect-naming)
- [Boolean methods read as assertions](https://docs.swift.org/latest/documentation/apiguidelines/boolean-assertions)
- [Protocols describing “what” read as nouns](https://docs.swift.org/latest/documentation/apiguidelines/protocol-nouns)
- [Protocols describing capability use suffixes](https://docs.swift.org/latest/documentation/apiguidelines/protocol-capability-suffixes)
- [Other names read as nouns](https://docs.swift.org/latest/documentation/apiguidelines/noun-names)