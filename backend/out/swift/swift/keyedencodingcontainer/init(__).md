
# init(\_:)

Creates a new instance with the given container.
```swift
init<Container>(_ container: Container) where K == Container.Key, Container : KeyedEncodingContainerProtocol
```

## Parameters

The container to hold.