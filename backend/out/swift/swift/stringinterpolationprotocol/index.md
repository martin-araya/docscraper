
# StringInterpolationProtocol

Represents the contents of a string literal with interpolations while it’s being built up.
```swift
protocol StringInterpolationProtocol
```

## Overview

Each `ExpressibleByStringInterpolation` type has an associated `StringInterpolation` type which conforms to `StringInterpolationProtocol`. Swift converts an expression like `` "The time is \(time)." as MyString `` into a series of statements similar to:
```swift
var interpolation = MyString.StringInterpolation(literalCapacity: 13,
                                                 interpolationCount: 1)

interpolation.appendLiteral("The time is ")
interpolation.appendInterpolation(time)
interpolation.appendLiteral(".")

MyString(stringInterpolation: interpolation)
```

The `StringInterpolation` type is responsible for collecting the segments passed to its `appendLiteral(_:)` and `appendInterpolation` methods and assembling them into a whole, converting as necessary. Once all of the segments are appended, the interpolation is passed to an `init(stringInterpolation:)` initializer on the type being created, which must extract the accumulated data from the `StringInterpolation`.
In simple cases, you can use `DefaultStringInterpolation` as the interpolation type for types that conform to the `ExpressibleByStringLiteral` protocol. To use the default interpolation, conform a type to `ExpressibleByStringInterpolation` and implement `` init(stringLiteral: String) ``. Values in interpolations are converted to strings, and then passed to that initializer just like any other string literal.
## Handling String Interpolations

With a custom interpolation type, each interpolated segment is translated into a call to a special `appendInterpolation` method. The contents of the interpolation’s parentheses are treated as the call’s argument list. That argument list can include multiple arguments and argument labels.
The following examples show how string interpolations are translated into calls to `appendInterpolation`:
- `\(x)` translates to `appendInterpolation(x)`
- `` \(x, y) `` translates to `` appendInterpolation(x, y) ``
- `` \(foo: x) `` translates to `` appendInterpolation(foo: x) ``
- `` \(x, foo: y) `` translates to `` appendInterpolation(x, foo: y) ``

The `appendInterpolation` methods in your custom type must be mutating instance methods that return `Void`. This code shows a custom interpolation type’s declaration of an `appendInterpolation` method that provides special validation for user input:
```swift
extension MyString.StringInterpolation {
    mutating func appendInterpolation(validating input: String) {
        // Perform validation of `input` and store for later use
    }
}
```

To use this interpolation method, create a string literal with an interpolation using the `validating` parameter label.
```swift
let userInput = readLine() ?? ""
let myString = "The user typed '\(validating: userInput)'." as MyString
```

`appendInterpolation` methods support virtually all features of methods: they can have any number of parameters, can specify labels for any or all of their parameters, can provide default values, can have variadic parameters, and can have parameters with generic types. Most importantly, they can be overloaded, so a type that conforms to `StringInterpolationProtocol` can provide several different `appendInterpolation` methods with different behaviors. An `appendInterpolation` method can also throw; when a user writes a literal with one of these interpolations, they must mark the string literal with `try` or one of its variants.
## Conforming Types

[DefaultStringInterpolation](https://docs.swift.org/latest/documentation/swift/defaultstringinterpolation)
## String Literals

- [ExpressibleByStringLiteral](https://docs.swift.org/latest/documentation/swift/expressiblebystringliteral)
- [ExpressibleByExtendedGraphemeClusterLiteral](https://docs.swift.org/latest/documentation/swift/expressiblebyextendedgraphemeclusterliteral)
- [ExpressibleByUnicodeScalarLiteral](https://docs.swift.org/latest/documentation/swift/expressiblebyunicodescalarliteral)
- [ExpressibleByStringInterpolation](https://docs.swift.org/latest/documentation/swift/expressiblebystringinterpolation)
- [DefaultStringInterpolation](https://docs.swift.org/latest/documentation/swift/defaultstringinterpolation)