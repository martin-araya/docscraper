
# buildPartialBlock(first:)

```swift
static func buildPartialBlock<R, W, C1, C2>(first regex: R) -> ChoiceOf<(W, C1?, C2?)> where R : RegexComponent, R.RegexOutput == (W, C1, C2)
```