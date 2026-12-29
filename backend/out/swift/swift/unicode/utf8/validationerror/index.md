
# Unicode.UTF8.ValidationError

The kind and location of a UTF-8 encoding error.
```swift
@frozen struct ValidationError
```

## Overview

Valid UTF-8 is represented by this table:
```mermaid
block-beta
columns 5
  h_0["<b>Scalar value</b>"]
  h_1["<b>Byte 0</b>"]
  h_2["<b>Byte 1</b>"]
  h_3["<b>Byte 2</b>"]
  h_4["<b>Byte 3</b>"]
  c_0_0["U+0000..U+007F"]
  c_0_1["00..7F"]
  c_0_2["-"]
  c_0_3["-"]
  c_0_4["-"]
  c_1_0["U+0080..U+07FF"]
  c_1_1["C2..DF"]
  c_1_2["80..BF"]
  c_1_3["-"]
  c_1_4["-"]
  c_2_0["U+0800..U+0FFF"]
  c_2_1["E0"]
  c_2_2["A0..BF"]
  c_2_3["80..BF"]
  c_2_4["-"]
  c_3_0["U+1000..U+CFFF"]
  c_3_1["E1..EC"]
  c_3_2["80..BF"]
  c_3_3["80..BF"]
  c_3_4["-"]
  c_4_0["U+D000..U+D7FF"]
  c_4_1["ED"]
  c_4_2["80..9F"]
  c_4_3["80..BF"]
  c_4_4["-"]
  c_5_0["U+E000..U+FFFF"]
  c_5_1["EE..EF"]
  c_5_2["80..BF"]
  c_5_3["80..BF"]
  c_5_4["-"]
  c_6_0["U+10000..U+3FFFF"]
  c_6_1["F0"]
  c_6_2["90..BF"]
  c_6_3["80..BF"]
  c_6_4["80..BF"]
  c_7_0["U+40000..U+FFFFF"]
  c_7_1["F1..F3"]
  c_7_2["80..BF"]
  c_7_3["80..BF"]
  c_7_4["80..BF"]
  c_8_0["U+100000..U+10FFFF"]
  c_8_1["F4"]
  c_8_2["80..8F"]
  c_8_3["80..BF"]
  c_8_4["80..BF"]
```

| Scalar value | Byte 0 | Byte 1 | Byte 2 | Byte 3 |
|---|---|---|---|---|
| U+0000..U+007F | 00..7F |  |  |  |
| U+0080..U+07FF | C2..DF | 80..BF |  |  |
| U+0800..U+0FFF | E0 | A0..BF | 80..BF |  |
| U+1000..U+CFFF | E1..EC | 80..BF | 80..BF |  |
| U+D000..U+D7FF | ED | 80..9F | 80..BF |  |
| U+E000..U+FFFF | EE..EF | 80..BF | 80..BF |  |
| U+10000..U+3FFFF | F0 | 90..BF | 80..BF | 80..BF |
| U+40000..U+FFFFF | F1..F3 | 80..BF | 80..BF | 80..BF |
| U+100000..U+10FFFF | F4 | 80..8F | 80..BF | 80..BF |


### Classifying errors

An *unexpected continuation* is when a continuation byte (`10xxxxxx`) occurs in a position that should be the start of a new scalar value. Unexpected continuations can often occur when the input contains arbitrary data instead of textual content. An unexpected continuation at the start of input might mean that the input was not correctly sliced along scalar boundaries or that it does not contain UTF-8.
A *truncated scalar* is a multi-byte sequence that is the start of a valid multi-byte scalar but is cut off before ending correctly. A truncated scalar at the end of the input might mean that only part of the entire input was received.
A *surrogate code point* (`U+D800..U+DFFF`) is invalid UTF-8. Surrogate code points are used by UTF-16 to encode scalars in the supplementary planes. Their presence may mean the input was encoded in a different 8-bit encoding, such as CESU-8, WTF-8, or Java’s Modified UTF-8.
An *invalid non-surrogate code point* is any code point higher than `U+10FFFF`. This can often occur when the input is arbitrary data instead of textual content.
An *overlong encoding* occurs when a scalar value that could have been encoded using fewer bytes is encoded in a longer byte sequence. Overlong encodings are invalid UTF-8 and can lead to security issues if not correctly detected:
- [https://nvd.nist.gov/vuln/detail/CVE-2008-2938](https://nvd.nist.gov/vuln/detail/CVE-2008-2938)
- [https://nvd.nist.gov/vuln/detail/CVE-2000-0884](https://nvd.nist.gov/vuln/detail/CVE-2000-0884)

An overlong encoding of `NUL`, `` 0xC0 0x80 ``, is used in Java’s Modified UTF-8 but is invalid UTF-8. Overlong encoding errors often catch attempts to bypass security measures.
### Reporting the range of the error

The range of the error reported follows the *Maximal subpart of an ill-formed subsequence* algorithm in which each error is either one byte long or ends before the first byte that is disallowed. See “U+FFFD Substitution of Maximal Subparts” in the Unicode Standard. Unicode started recommending this algorithm in version 6 and is adopted by the W3C.
The maximal subpart algorithm will produce a single multi-byte range for a truncated scalar (a multi-byte sequence that is the start of a valid multi-byte scalar but is cut off before ending correctly). For all other errors (including overlong encodings, surrogates, and invalid code points), it will produce an error per byte.
Since overlong encodings, surrogates, and invalid code points are erroneous by the second byte (at the latest), the above definition produces the same ranges as defining such a sequence as a truncated scalar error followed by unexpected continuation byte errors. The more semantically-rich classification is reported.
For example, a surrogate code point sequence `` ED A0 80 `` will be reported as three `.surrogateCodePointByte` errors rather than a `.truncatedScalar` followed by two `.unexpectedContinuationByte` errors.
Other commonly reported error ranges can be constructed from this result. For example, PEP 383’s error-per-byte can be constructed by mapping over the reported range. Similarly, constructing a single error for the longest invalid byte range can be constructed by joining adjacent error ranges.
```mermaid
block-beta
columns 9
  h_0["<b>Algorithm</b>"]
  h_1["<b>61</b>"]
  h_2["<b>F1</b>"]
  h_3["<b>80</b>"]
  h_4["<b>80</b>"]
  h_5["<b>E1</b>"]
  h_6["<b>80</b>"]
  h_7["<b>C2</b>"]
  h_8["<b>62</b>"]
  c_0_0["Longest range"]
  c_0_1["U+61"]
  c_0_2["err"]
  c_0_3["-"]
  c_0_4["-"]
  c_0_5["-"]
  c_0_6["-"]
  c_0_7["-"]
  c_0_8["U+62"]
  c_1_0["Maximal subpart"]
  c_1_1["U+61"]
  c_1_2["err"]
  c_1_3["-"]
  c_1_4["-"]
  c_1_5["err"]
  c_1_6["-"]
  c_1_7["err"]
  c_1_8["U+62"]
  c_2_0["Error per byte"]
  c_2_1["U+61"]
  c_2_2["err"]
  c_2_3["err"]
  c_2_4["err"]
  c_2_5["err"]
  c_2_6["err"]
  c_2_7["err"]
  c_2_8["U+62"]
```

| Algorithm | 61 | F1 | 80 | 80 | E1 | 80 | C2 | 62 |
|---|---|---|---|---|---|---|---|---|
| Longest range | U+61 | err |  |  |  |  |  | U+62 |
| Maximal subpart | U+61 | err |  |  | err |  | err | U+62 |
| Error per byte | U+61 | err | err | err | err | err | err | U+62 |


## Conforms To

[Copyable](https://docs.swift.org/latest/documentation/swift/copyable) · [CustomStringConvertible](https://docs.swift.org/latest/documentation/swift/customstringconvertible) · [Equatable](https://docs.swift.org/latest/documentation/swift/equatable) · [Error](https://docs.swift.org/latest/documentation/swift/error) · [Escapable](https://docs.swift.org/latest/documentation/swift/escapable) · [Hashable](https://docs.swift.org/latest/documentation/swift/hashable) · [Sendable](https://docs.swift.org/latest/documentation/swift/sendable) · [SendableMetatype](https://docs.swift.org/latest/documentation/swift/sendablemetatype)