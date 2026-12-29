
# inferringMoves()

Returns a new collection difference with associations between individual elements that have been removed and inserted only once.
```swift
func inferringMoves() -> CollectionDifference<ChangeElement>
```

## Return Value

A collection difference with all possible moves inferred.
## Discussion

O(*n*) where *n* is the number of collection differences.