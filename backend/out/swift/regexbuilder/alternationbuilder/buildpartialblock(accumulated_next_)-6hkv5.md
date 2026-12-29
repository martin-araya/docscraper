
# buildPartialBlock(accumulated:next:)

```swift
static func buildPartialBlock<W1, C1>(accumulated: some RegexComponent, next: some RegexComponent<(W1, C1)>) -> ChoiceOf<(Substring, C1?)>
```