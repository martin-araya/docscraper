
# LocalTestingDistributedActorSystem

A `DistributedActorSystem` designed for local only testing.
```swift
final class LocalTestingDistributedActorSystem
```

## Overview

It will crash on any attempt of remote communication, but can be useful for learning about `` distributed actor `` isolation, as well as early prototyping stages of development where a real system is not necessary yet.
## Conforms To

[DistributedActorSystem](https://docs.swift.org/latest/documentation/distributed/distributedactorsystem) · [Sendable](https://docs.swift.org/latest/documentation/swift/sendable) · [SendableMetatype](https://docs.swift.org/latest/documentation/swift/sendablemetatype)
## Local Testing

- [LocalTestingActorID](https://docs.swift.org/latest/documentation/distributed/localtestingactorid)
- [LocalTestingActorAddress](https://docs.swift.org/latest/documentation/distributed/localtestingactoraddress)
- [LocalTestingInvocationEncoder](https://docs.swift.org/latest/documentation/distributed/localtestinginvocationencoder)
- [LocalTestingInvocationDecoder](https://docs.swift.org/latest/documentation/distributed/localtestinginvocationdecoder)
- [LocalTestingInvocationResultHandler](https://docs.swift.org/latest/documentation/distributed/localtestinginvocationresulthandler)