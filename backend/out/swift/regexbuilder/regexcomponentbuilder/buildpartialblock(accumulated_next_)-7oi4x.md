
# buildPartialBlock(accumulated:next:)

```swift
static func buildPartialBlock<W0, W1, C1, C2, C3, C4, C5>(accumulated: some RegexComponent<(W0, C1, C2, C3)>, next: some RegexComponent<(W1, C4, C5)>) -> Regex<(Substring, C1, C2, C3, C4, C5)>
```