
# ObservationIgnored()

Disables observation tracking of a property.
```swift
@attached(accessor) macro ObservationIgnored()
```

## Overview

By default, an object can observe any property of an observable type that is accessible to the observing object. To prevent observation of an accessible property, attach the `ObservationIgnored` macro to the property.
## Fine-tuning

- [ObservationTracked()](https://docs.swift.org/latest/documentation/observation/observationtracked())