
# DistributedActorCodingError

Error thrown by distributed actor systems while encountering encoding/decoding issues.
```swift
struct DistributedActorCodingError
```

## Overview

Also thrown when an attempt to decode [DistributedActor](https://docs.swift.org/latest/documentation/distributed/distributedactor) is made, but no [DistributedActorSystem](https://docs.swift.org/latest/documentation/distributed/distributedactorsystem) is available in the `Decoder`’s `userInfo[.actorSystemKey]`, as it is required to perform the resolve call.
## Conforms To

[DistributedActorSystemError](https://docs.swift.org/latest/documentation/distributed/distributedactorsystemerror) · [Error](https://docs.swift.org/latest/documentation/swift/error) · [Sendable](https://docs.swift.org/latest/documentation/swift/sendable) · [SendableMetatype](https://docs.swift.org/latest/documentation/swift/sendablemetatype)
## Errors

- [DistributedActorSystemError](https://docs.swift.org/latest/documentation/distributed/distributedactorsystemerror)
- [ExecuteDistributedTargetError](https://docs.swift.org/latest/documentation/distributed/executedistributedtargeterror)
- [LocalTestingDistributedActorSystemError](https://docs.swift.org/latest/documentation/distributed/localtestingdistributedactorsystemerror)