
# buildPartialBlock(accumulated:next:)

```swift
static func buildPartialBlock<W0, C1, C2>(accumulated: some RegexComponent<(W0, C1, C2)>, next: some RegexComponent) -> ChoiceOf<(Substring, C1, C2)>
```