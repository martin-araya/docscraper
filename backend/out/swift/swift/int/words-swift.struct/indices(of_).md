
# indices(of:)

Returns the indices of all the elements that are equal to the given element.
```swift
func indices(of element: Element) -> RangeSet<Index>
```

## Parameters

An element to look for in the collection.
## Return Value

A set of the indices of the elements that are equal to `element`.
## Discussion

For example, you can use this method to find all the places that a particular letter occurs in a string.
```swift
let str = "Fresh cheese in a breeze"
let allTheEs = str.indices(of: "e")
// str[allTheEs].count == 7
```

O(*n*), where *n* is the length of the collection.