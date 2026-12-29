
# update(repeating:)

Updates every element of this buffer’s initialized memory.
```swift
func update(repeating repeatedValue: Element)
```

## Parameters

The value used when updating this pointer’s memory.
## Discussion

The buffer’s memory must be initialized or its `Element` type must be a trivial type.
All buffer elements must already be initialized.