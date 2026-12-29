
# Substring

A slice of a string.
```swift
@frozen struct Substring
```

## Overview

When you create a slice of a string, a `Substring` instance is the result. Operating on substrings is fast and efficient because a substring shares its storage with the original string. The `Substring` type presents the same interface as `String`, so you can avoid or defer any copying of the string’s contents.
The following example creates a `greeting` string, and then finds the substring of the first sentence:
```swift
let greeting = "Hi there! It's nice to meet you! 👋"
let endOfSentence = greeting.firstIndex(of: "!")!
let firstSentence = greeting[...endOfSentence]
// firstSentence == "Hi there!"
```

You can perform many string operations on a substring. Here, we find the length of the first sentence and create an uppercase version.
```swift
print("'\(firstSentence)' is \(firstSentence.count) characters long.")
// Prints "'Hi there!' is 9 characters long."

let shoutingSentence = firstSentence.uppercased()
// shoutingSentence == "HI THERE!"
```

## Converting a Substring to a String

This example defines a `rawData` string with some unstructured data, and then uses the string’s `prefix(while:)` method to create a substring of the numeric prefix:
```swift
let rawInput = "126 a.b 22219 zzzzzz"
let numericPrefix = rawInput.prefix(while: { "0"..."9" ~= $0 })
// numericPrefix is the substring "126"
```

When you need to store a substring or pass it to a function that requires a `String` instance, you can convert it to a `String` by using the `String(_:)` initializer. Calling this initializer copies the contents of the substring to a new string.
```swift
func parseAndAddOne(_ s: String) -> Int {
    return Int(s, radix: 10)! + 1
}
_ = parseAndAddOne(numericPrefix)
// error: cannot convert value...
let incrementedPrefix = parseAndAddOne(String(numericPrefix))
// incrementedPrefix == 127
```

Alternatively, you can convert the function that takes a `String` to one that is generic over the `StringProtocol` protocol. The following code declares a generic version of the `parseAndAddOne(_:)` function:
```swift
func genericParseAndAddOne<S: StringProtocol>(_ s: S) -> Int {
    return Int(s, radix: 10)! + 1
}
let genericallyIncremented = genericParseAndAddOne(numericPrefix)
// genericallyIncremented == 127
```

You can call this generic function with an instance of either `String` or `Substring`.
Don’t store substrings longer than you need them to perform a specific operation. A substring holds a reference to the entire storage of the string it comes from, not just to the portion it presents, even when there is no other reference to the original string. Storing substrings may, therefore, prolong the lifetime of string data that is no longer otherwise accessible, which can appear to be memory leakage.
## Conforms To

[BidirectionalCollection](https://docs.swift.org/latest/documentation/swift/bidirectionalcollection) · [Collection](https://docs.swift.org/latest/documentation/swift/collection) · [Comparable](https://docs.swift.org/latest/documentation/swift/comparable) · [Copyable](https://docs.swift.org/latest/documentation/swift/copyable) · [CustomDebugStringConvertible](https://docs.swift.org/latest/documentation/swift/customdebugstringconvertible) · [CustomReflectable](https://docs.swift.org/latest/documentation/swift/customreflectable) · [CustomStringConvertible](https://docs.swift.org/latest/documentation/swift/customstringconvertible) · [Equatable](https://docs.swift.org/latest/documentation/swift/equatable) · [Escapable](https://docs.swift.org/latest/documentation/swift/escapable) · [ExpressibleByExtendedGraphemeClusterLiteral](https://docs.swift.org/latest/documentation/swift/expressiblebyextendedgraphemeclusterliteral) · [ExpressibleByStringInterpolation](https://docs.swift.org/latest/documentation/swift/expressiblebystringinterpolation) · [ExpressibleByStringLiteral](https://docs.swift.org/latest/documentation/swift/expressiblebystringliteral) · [ExpressibleByUnicodeScalarLiteral](https://docs.swift.org/latest/documentation/swift/expressiblebyunicodescalarliteral) · [Hashable](https://docs.swift.org/latest/documentation/swift/hashable) · [LosslessStringConvertible](https://docs.swift.org/latest/documentation/swift/losslessstringconvertible) · [RangeReplaceableCollection](https://docs.swift.org/latest/documentation/swift/rangereplaceablecollection) · [RegexComponent](https://docs.swift.org/latest/documentation/swift/regexcomponent) · [Sendable](https://docs.swift.org/latest/documentation/swift/sendable) · [SendableMetatype](https://docs.swift.org/latest/documentation/swift/sendablemetatype) · [Sequence](https://docs.swift.org/latest/documentation/swift/sequence) · [StringProtocol](https://docs.swift.org/latest/documentation/swift/stringprotocol) · [TextOutputStream](https://docs.swift.org/latest/documentation/swift/textoutputstream) · [TextOutputStreamable](https://docs.swift.org/latest/documentation/swift/textoutputstreamable)
## Related String Types

- [StringProtocol](https://docs.swift.org/latest/documentation/swift/stringprotocol)
- [String.Index](https://docs.swift.org/latest/documentation/swift/string/index)
- [String.CharacterView](https://docs.swift.org/latest/documentation/swift/string/characterview)
- [String.UnicodeScalarView](https://docs.swift.org/latest/documentation/swift/string/unicodescalarview)
- [String.UTF16View](https://docs.swift.org/latest/documentation/swift/string/utf16view)
- [String.UTF8View](https://docs.swift.org/latest/documentation/swift/string/utf8view)
- [String.Iterator](https://docs.swift.org/latest/documentation/swift/string/iterator)
- [String.Output](https://docs.swift.org/latest/documentation/swift/string/output)