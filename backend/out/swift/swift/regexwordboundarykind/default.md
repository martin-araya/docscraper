
# default

A word boundary algorithm that implements the “default word boundary” Unicode recommendation.
```swift
static var `default`: `Self` { get }
```

## Discussion

Default word boundaries use a Unicode algorithm that handles some cases better than simple word boundaries, such as words with internal punctuation, changes in script, and Emoji.