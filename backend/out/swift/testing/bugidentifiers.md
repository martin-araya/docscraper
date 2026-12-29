
# Interpreting bug identifiers

Examine how the testing library interprets bug identifiers provided by developers.
## Overview

The testing library supports two distinct ways to identify a bug:
1. A URL linking to more information about the bug; and
2. A unique identifier in the bug’s associated bug-tracking system.

“Bugs” as described in this document may also be referred to as “issues.” To avoid confusion with the [Issue](https://docs.swift.org/latest/documentation/testing/issue) type in the testing library, this document consistently refers to them as “bugs.”
A bug may have both an associated URL *and* an associated unique identifier. It must have at least one or the other in order for the testing library to be able to interpret it correctly.
To create an instance of [Bug](https://docs.swift.org/latest/documentation/testing/bug) with a URL, use the [bug(\_:\_:)](https://docs.swift.org/latest/documentation/testing/trait/bug(_:_:)) trait. At compile time, the testing library will validate that the given string can be parsed as a URL according to [RFC 3986](https://www.ietf.org/rfc/rfc3986.txt).
To create an instance of [Bug](https://docs.swift.org/latest/documentation/testing/bug) with a bug’s unique identifier, use the [bug(\_:id:\_:)](https://docs.swift.org/latest/documentation/testing/trait/bug(_:id:_:)-10yf5) trait. The testing library does not require that a bug’s unique identifier match any particular format, but will interpret unique identifiers starting with `"FB"` as referring to bugs tracked with the [Apple Feedback Assistant](https://feedbackassistant.apple.com). For convenience, you can also directly pass an integer as a bug’s identifier using [bug(\_:id:\_:)](https://docs.swift.org/latest/documentation/testing/trait/bug(_:id:_:)-3vtpl).
### Examples

```mermaid
block-beta
columns 2
  h_0["<b>Trait Function</b>"]
  h_1["<b>Inferred Bug-Tracking System</b>"]
  c_0_0["`` .bug(id: 12345) ``"]
  c_0_1["None"]
  c_1_0["`` .bug(id: '12345') ``"]
  c_1_1["None"]
  c_2_0["`` .bug('https://www.example.com?id=12345', id: '12345') ``"]
  c_2_1["None"]
  c_3_0["`.bug('https://github.com/swiftlang/swift/pull/12345')`"]
  c_3_1["GitHub Issues for the Swift project"]
  c_4_0["`.bug('https://bugs.webkit.org/show_bug.cgi?id=12345')`"]
  c_4_1["WebKit Bugzilla"]
  c_5_0["`` .bug(id: 'FB12345') ``"]
  c_5_1["Apple Feedback Assistant"]
```

| Trait Function | Inferred Bug-Tracking System |
|---|---|
| `` .bug(id: 12345) `` | None |
| `` .bug(id: "12345") `` | None |
| `` .bug("https://www.example.com?id=12345", id: "12345") `` | None |
| `.bug("https://github.com/swiftlang/swift/pull/12345")` | [GitHub Issues for the Swift project](https://github.com/swiftlang/swift/issues) |
| `.bug("https://bugs.webkit.org/show_bug.cgi?id=12345")` | [WebKit Bugzilla](https://bugs.webkit.org/) |
| `` .bug(id: "FB12345") `` | Apple Feedback Assistant |


## Annotating tests

- [Adding tags to tests](https://docs.swift.org/latest/documentation/testing/addingtags)
- [Adding comments to tests](https://docs.swift.org/latest/documentation/testing/addingcomments)
- [Associating bugs with tests](https://docs.swift.org/latest/documentation/testing/associatingbugs)
- [Tag()](https://docs.swift.org/latest/documentation/testing/tag())
- [bug(\_:\_:)](https://docs.swift.org/latest/documentation/testing/trait/bug(_:_:))
- [bug(\_:id:\_:)](https://docs.swift.org/latest/documentation/testing/trait/bug(_:id:_:)-10yf5)
- [bug(\_:id:\_:)](https://docs.swift.org/latest/documentation/testing/trait/bug(_:id:_:)-3vtpl)