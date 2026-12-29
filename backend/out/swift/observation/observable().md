
# Observable()

Defines and implements conformance of the Observable protocol.
```swift
@attached(member, names: named(_$observationRegistrar), named(access), named(withMutation), named(shouldNotifyObservers)) @attached(memberAttribute) @attached(extension, conformances: Observable) macro Observable()
```

## Requirements

- [Applying Macros](https://docs.swift.org/latest/documentation/swift/applying-macros)

## Overview

This macro adds observation support to a custom type and conforms the type to the [Observable](https://docs.swift.org/latest/documentation/observation/observable) protocol. For example, the following code applies the `Observable` macro to the type `Car` making it observable:
```swift
@Observable
class Car {
   var name: String = ""
   var needsRepairs: Bool = false

   init(name: String, needsRepairs: Bool = false) {
       self.name = name
       self.needsRepairs = needsRepairs
   }
}
```

## Observable conformance

- [Observable](https://docs.swift.org/latest/documentation/observation/observable)