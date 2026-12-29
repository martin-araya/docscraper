
# access(\_:keyPath:)

Registers access to a specific property for observation.
```swift
func access<Subject, Member>(_ subject: Subject, keyPath: KeyPath<Subject, Member>) where Subject : Observable
```

## Parameters

An instance of an observable type.
The key path of an observed property.
## Identifying transactional access

- [withMutation(of:keyPath:\_:)](https://docs.swift.org/latest/documentation/observation/observationregistrar/withmutation(of:keypath:_:))