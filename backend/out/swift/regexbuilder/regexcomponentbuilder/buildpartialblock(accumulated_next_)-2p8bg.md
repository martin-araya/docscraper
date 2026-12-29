
# buildPartialBlock(accumulated:next:)

```swift
static func buildPartialBlock<W0, W1, C1, C2>(accumulated: some RegexComponent<(W0, C1)>, next: some RegexComponent<(W1, C2)>) -> Regex<(Substring, C1, C2)>
```