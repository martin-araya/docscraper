
# init(\_:)

Creates a character from a single-character string.
```swift
init(_ s: String)
```

## Parameters

The single-character string to convert to a `Character` instance. `s` must contain exactly one extended grapheme cluster.
## Discussion

The following example creates a new character from the uppercase version of a string that only holds one character.
```swift
let a = "a"
let capitalA = Character(a.uppercased())
```