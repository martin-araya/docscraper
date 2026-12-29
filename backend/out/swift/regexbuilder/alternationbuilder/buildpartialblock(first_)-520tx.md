
# buildPartialBlock(first:)

```swift
static func buildPartialBlock<R, W, C1>(first regex: R) -> ChoiceOf<(W, C1?)> where R : RegexComponent, R.RegexOutput == (W, C1)
```