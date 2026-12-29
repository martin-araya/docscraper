
# buildPartialBlock(accumulated:next:)

```swift
static func buildPartialBlock<W0, C1, C2, W1, C3, C4, C5>(accumulated: some RegexComponent<(W0, C1, C2)>, next: some RegexComponent<(W1, C3, C4, C5)>) -> ChoiceOf<(Substring, C1, C2, C3?, C4?, C5?)>
```