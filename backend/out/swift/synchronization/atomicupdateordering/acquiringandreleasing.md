
# acquiringAndReleasing

An acquiring-and-releasing operation is a combination of `.acquiring` and `.releasing` operation on the same variable.
```swift
static var acquiringAndReleasing: `Self` { get }
```

## Discussion

This value corresponds to `std::memory_order_acq_rel` in C++.