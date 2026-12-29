
# DistributedActorSystemError

Error protocol to which errors thrown by any `DistributedActorSystem` should conform.
```swift
protocol DistributedActorSystemError : Error
```

## Inherits From

[Error](https://docs.swift.org/latest/documentation/swift/error) · [Sendable](https://docs.swift.org/latest/documentation/swift/sendable) · [SendableMetatype](https://docs.swift.org/latest/documentation/swift/sendablemetatype)
## Conforming Types

[DistributedActorCodingError](https://docs.swift.org/latest/documentation/distributed/distributedactorcodingerror) · [ExecuteDistributedTargetError](https://docs.swift.org/latest/documentation/distributed/executedistributedtargeterror) · [LocalTestingDistributedActorSystemError](https://docs.swift.org/latest/documentation/distributed/localtestingdistributedactorsystemerror)
## Errors

- [DistributedActorCodingError](https://docs.swift.org/latest/documentation/distributed/distributedactorcodingerror)
- [ExecuteDistributedTargetError](https://docs.swift.org/latest/documentation/distributed/executedistributedtargeterror)
- [LocalTestingDistributedActorSystemError](https://docs.swift.org/latest/documentation/distributed/localtestingdistributedactorsystemerror)