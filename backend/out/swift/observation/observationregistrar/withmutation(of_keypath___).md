
# withMutation(of:keyPath:\_:)

Identifies mutations to the transactions registered for observers.
```swift
func withMutation<Subject, Member, T>(of subject: Subject, keyPath: KeyPath<Subject, Member>, _ mutation: () throws -> T) rethrows -> T where Subject : Observable
```

## Parameters

An instance of an observable type.
The key path of an observed property.
A closure that provides the mutation to apply.
## Discussion

This method calls [willSet(\_:keyPath:)](https://docs.swift.org/latest/documentation/observation/observationregistrar/willset(_:keypath:)) before the mutation. Then it calls [didSet(\_:keyPath:)](https://docs.swift.org/latest/documentation/observation/observationregistrar/didset(_:keypath:)) after the mutation.
## Identifying transactional access

- [access(\_:keyPath:)](https://docs.swift.org/latest/documentation/observation/observationregistrar/access(_:keypath:))