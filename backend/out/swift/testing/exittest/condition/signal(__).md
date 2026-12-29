
# signal(\_:)

Creates a condition that matches when a process exits with a given signal.
```swift
static func signal(_ signal: CInt) -> ExitTest.Condition
```

## Parameters

The signal that caused the process to exit.
## Requirements

- [Exit testing](https://docs.swift.org/latest/documentation/testing/exit-testing)

## Discussion

The C programming language defines a number of standard signals. Platforms may additionally define their own non-standard signal codes:
```mermaid
block-beta
columns 2
  h_0["<b>Platform</b>"]
  h_1["<b>Header</b>"]
  c_0_0["macOS"]
  c_0_1["\"]
  c_1_0["Linux"]
  c_1_1["\"]
  c_2_0["FreeBSD"]
  c_2_1["\)"]
  c_3_0["OpenBSD"]
  c_3_1["\"]
  c_4_0["Windows"]
  c_4_1["\"]
```

| Platform | Header |
|---|---|
| macOS | [\<signal.h\>](https://developer.apple.com/library/archive/documentation/System/Conceptual/ManPages_iPhoneOS/man3/signal.3.html) |
| Linux | [\<signal.h\>](https://www.kernel.org/doc/man-pages/online/pages/man7/signal.7.html) |
| FreeBSD | [\<signal.h\>](https://man.freebsd.org/cgi/man.cgi?signal(3)) |
| OpenBSD | [\<signal.h\>](https://man.openbsd.org/signal.3) |
| Windows | [\<signal.h\>](https://learn.microsoft.com/en-us/cpp/c-runtime-library/signal-constants) |


## Failing exit conditions

- [failure](https://docs.swift.org/latest/documentation/testing/exittest/condition/failure)
- [exitCode(\_:)](https://docs.swift.org/latest/documentation/testing/exittest/condition/exitcode(_:))