
# buildPartialBlock(accumulated:next:)

```swift
static func buildPartialBlock<W0, W1, C1>(accumulated: some RegexComponent<W0>, next: some RegexComponent<(W1, C1)>) -> Regex<(Substring, C1)>
```