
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