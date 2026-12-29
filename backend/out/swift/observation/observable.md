
# Observable

A type that emits notifications to observers when underlying data changes.
```swift
protocol Observable
```

## Requirements

- [Applying Macros](https://docs.swift.org/latest/documentation/swift/applying-macros)

## Overview

Conforming to this protocol signals to other APIs that the type supports observation. However, applying the `Observable` protocol by itself to a type doesn’t add observation functionality to the type. Instead, always use the [Observable()](https://docs.swift.org/latest/documentation/observation/observable()) macro when adding observation support to a type.
## Observable conformance

- [Observable()](https://docs.swift.org/latest/documentation/observation/observable())