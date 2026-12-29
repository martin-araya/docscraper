
# filter(\_:)

```swift
func filter<E>(_ isIncluded: (Element) throws(E) -> Bool) throws(E) -> String where E : Error
```