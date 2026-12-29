
# Error

A type representing an error value that can be thrown.
```swift
protocol Error : Sendable
```

## Overview

Any type that declares conformance to the `Error` protocol can be used to represent an error in Swift’s error handling system. Because the `Error` protocol has no requirements of its own, you can declare conformance on any custom type you create.
## Using Enumerations as Errors

Swift’s enumerations are well suited to represent simple errors. Create an enumeration that conforms to the `Error` protocol with a case for each possible error. If there are additional details about the error that could be helpful for recovery, use associated values to include that information.
The following example shows an `IntParsingError` enumeration that captures two different kinds of errors that can occur when parsing an integer from a string: overflow, where the value represented by the string is too large for the integer data type, and invalid input, where nonnumeric characters are found within the input.
```swift
enum IntParsingError: Error {
    case overflow
    case invalidInput(Character)
}
```

The `invalidInput` case includes the invalid character as an associated value.
The next code sample shows a possible extension to the `Int` type that parses the integer value of a `String` instance, throwing an error when there is a problem during parsing.
```swift
extension Int {
    init(validating input: String) throws {
        // ...
        let c = _nextCharacter(from: input)
        if !_isValid(c) {
            throw IntParsingError.invalidInput(c)
        }
        // ...
    }
}
```

When calling the new `Int` initializer within a `do` statement, you can use pattern matching to match specific cases of your custom error type and access their associated values, as in the example below.
```swift
do {
    let price = try Int(validating: "$100")
} catch IntParsingError.invalidInput(let invalid) {
    print("Invalid character: '\(invalid)'")
} catch IntParsingError.overflow {
    print("Overflow error")
} catch {
    print("Other error")
}
// Prints "Invalid character: '$'"
```

## Including More Data in Errors

Sometimes you may want different error states to include the same common data, such as the position in a file or some of your application’s state. When you do, use a structure to represent errors. The following example uses a structure to represent an error when parsing an XML document, including the line and column numbers where the error occurred:
```swift
struct XMLParsingError: Error {
    enum Kind {
        case invalidCharacter
        case mismatchedTag
        case internalError
    }

    let line: Int
    let column: Int
    let kind: Kind
}

func parse(_ source: String) throws -> XMLDoc {
    // ...
    throw XMLParsingError(line: 19, column: 5, kind: .mismatchedTag)
    // ...
}
```

Once again, use pattern matching to conditionally catch errors. Here’s how you can catch any `XMLParsingError` errors thrown by the `parse(_:)` function:
```swift
do {
    let xmlDoc = try parse(myXMLData)
} catch let e as XMLParsingError {
    print("Parsing error: \(e.kind) [\(e.line):\(e.column)]")
} catch {
    print("Other error: \(error)")
}
// Prints "Parsing error: mismatchedTag [19:5]"
```

## Inherits From

[Sendable](https://docs.swift.org/latest/documentation/swift/sendable) · [SendableMetatype](https://docs.swift.org/latest/documentation/swift/sendablemetatype)
## Inherited By

[DistributedActorSystemError](https://docs.swift.org/latest/documentation/distributed/distributedactorsystemerror)
## Conforming Types

[CancellationError](https://docs.swift.org/latest/documentation/swift/cancellationerror) · [DecodingError](https://docs.swift.org/latest/documentation/swift/decodingerror) · [DemanglingError](https://docs.swift.org/latest/documentation/runtime/demanglingerror) · [DistributedActorCodingError](https://docs.swift.org/latest/documentation/distributed/distributedactorcodingerror) · [EncodingError](https://docs.swift.org/latest/documentation/swift/encodingerror) · [ExecuteDistributedTargetError](https://docs.swift.org/latest/documentation/distributed/executedistributedtargeterror) · [LocalTestingDistributedActorSystemError](https://docs.swift.org/latest/documentation/distributed/localtestingdistributedactorsystemerror) · [Never](https://docs.swift.org/latest/documentation/swift/never) · [Unicode.UTF8.ValidationError](https://docs.swift.org/latest/documentation/swift/unicode/utf8/validationerror) · [Unicode.UTF8.ValidationError.Kind](https://docs.swift.org/latest/documentation/swift/unicode/utf8/validationerror/kind-swift.struct)
## Errors

- [Result](https://docs.swift.org/latest/documentation/swift/result)