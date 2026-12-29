
# buildPartialBlock(accumulated:next:)

```swift
static func buildPartialBlock<W1, C1, C2, C3, C4>(accumulated: some RegexComponent, next: some RegexComponent<(W1, C1, C2, C3, C4)>) -> ChoiceOf<(Substring, C1?, C2?, C3?, C4?)>
```