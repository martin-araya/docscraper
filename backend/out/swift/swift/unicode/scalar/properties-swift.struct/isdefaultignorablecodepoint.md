
# isDefaultIgnorableCodePoint

A Boolean value indicating whether the scalar is a default-ignorable code point.
```swift
var isDefaultIgnorableCodePoint: Bool { get }
```

## Discussion

Default-ignorable code points are those that should be ignored by default in rendering (unless explicitly supported). They have no visible glyph or advance width in and of themselves, although they may affect the display, positioning, or adornment of adjacent or surrounding characters.
This property corresponds to the “Default\_Ignorable\_Code\_Point” and the “Other\_Default\_Ignorable\_Code\_point” properties in the [Unicode Standard](http://www.unicode.org/versions/latest/).