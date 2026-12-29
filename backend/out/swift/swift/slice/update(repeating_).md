
# update(repeating:)

Updates every element of this buffer slice’s initialized memory.
```swift
func update<Element>(repeating repeatedValue: Element) where Base == UnsafeMutableBufferPointer<Element>
```

## Parameters

The value used when updating this pointer’s memory.
## Discussion

The buffer slice’s memory must be initialized or its `Element` must be a trivial type.
All buffer elements must already be initialized.