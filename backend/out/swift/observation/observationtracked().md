
# ObservationTracked()

Synthesizes a property for accessors.
```swift
@attached(accessor, names: named(init), named(get), named(set), named(_modify)) @attached(peer, names: prefixed(`_`)) macro ObservationTracked()
```

## Overview

The [Observation](https://docs.swift.org/latest/documentation/observation) module uses this macro. Its use outside of the framework isn’t necessary.
## Fine-tuning

- [ObservationIgnored()](https://docs.swift.org/latest/documentation/observation/observationignored())