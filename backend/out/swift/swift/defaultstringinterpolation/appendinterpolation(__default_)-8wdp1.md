
# appendInterpolation(\_:default:)

Interpolates the given optional value’s textual representation, or the specified default string, into the string literal being created.
```swift
mutating func appendInterpolation<T>(_ value: T?, default: @autoclosure () -> some StringProtocol) where T : CustomStringConvertible, T : TextOutputStreamable
```

## Parameters

The value to include in a string interpolation, if non-`nil`.
The string to include if `value` is `nil`.
## Discussion

You don’t need to call this method directly. It’s used by the compiler when interpreting string interpolations where you provide a `default` parameter. For example, the following code implicitly calls this method, using the value of the `default` parameter when `value` is `nil`:
```swift
var age: Int? = 48
print("Your age is \(age, default: "unknown")")
// Prints: Your age is 48
age = nil
print("Your age is \(age, default: "unknown")")
// Prints: Your age is unknown
```