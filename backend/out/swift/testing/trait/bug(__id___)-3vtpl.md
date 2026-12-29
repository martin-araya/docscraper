
# bug(\_:id:\_:)

Constructs a bug to track with a test.
```swift
static func bug(_ url: String? = nil, id: some Numeric, _ title: Comment? = nil) -> Self
```

## Parameters

A URL that refers to this bug in the associated bug-tracking system.
The unique identifier of this bug in its associated bug-tracking system.
Optionally, the human-readable title of the bug.
## Return Value

An instance of [Bug](https://docs.swift.org/latest/documentation/testing/bug) that represents the specified bug.
## Requirements

- [Associating bugs with tests](https://docs.swift.org/latest/documentation/testing/associatingbugs)
- [Interpreting bug identifiers](https://docs.swift.org/latest/documentation/testing/bugidentifiers)
- [Enabling and disabling tests](https://docs.swift.org/latest/documentation/testing/enablinganddisabling)

## Annotating tests

- [Adding tags to tests](https://docs.swift.org/latest/documentation/testing/addingtags)
- [Adding comments to tests](https://docs.swift.org/latest/documentation/testing/addingcomments)
- [Associating bugs with tests](https://docs.swift.org/latest/documentation/testing/associatingbugs)
- [Interpreting bug identifiers](https://docs.swift.org/latest/documentation/testing/bugidentifiers)
- [Tag()](https://docs.swift.org/latest/documentation/testing/tag())
- [bug(\_:\_:)](https://docs.swift.org/latest/documentation/testing/trait/bug(_:_:))
- [bug(\_:id:\_:)](https://docs.swift.org/latest/documentation/testing/trait/bug(_:id:_:)-10yf5)