
# filter(\_:)

Returns a new collection of the same type containing, in order, the elements of the original collection that satisfy the given predicate.
```swift
consuming func filter<E>(_ isIncluded: (Element) throws(E) -> Bool) throws(E) -> Self where E : Error
```

## Parameters

A closure that takes an element of the sequence as its argument and returns a Boolean value indicating whether the element should be included in the returned collection.
## Return Value

A collection of the elements that `isIncluded` allowed.
## Discussion

In this example, `filter(_:)` is used to include only names shorter than five characters.
```swift
let cast = ["Vivien", "Marlon", "Kim", "Karl"]
let shortNames = cast.filter { $0.count < 5 }
print(shortNames)
// Prints "["Kim", "Karl"]"
```

O(*n*), where *n* is the length of the collection.