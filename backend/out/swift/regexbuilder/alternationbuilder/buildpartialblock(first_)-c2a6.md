
# buildPartialBlock(first:)

```swift
static func buildPartialBlock<R, W, C1, C2, C3>(first regex: R) -> ChoiceOf<(W, C1?, C2?, C3?)> where R : RegexComponent, R.RegexOutput == (W, C1, C2, C3)
```