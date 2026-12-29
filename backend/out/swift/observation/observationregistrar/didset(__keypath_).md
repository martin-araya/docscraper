
# didSet(\_:keyPath:)

A property observation called after setting the value of the subject.
```swift
func didSet<Subject, Member>(_ subject: Subject, keyPath: KeyPath<Subject, Member>) where Subject : Observable
```

## Parameters

An instance of an observable type.
The key path of an observed property.
## Receiving change notifications

- [willSet(\_:keyPath:)](https://docs.swift.org/latest/documentation/observation/observationregistrar/willset(_:keypath:))