
# exitCode(\_:)

Creates a condition that matches when a process terminates with a given exit code.
```swift
static func exitCode(_ exitCode: CInt) -> ExitTest.Condition
```

## Parameters

The exit code reported by the process.
## Requirements

- [Exit testing](https://docs.swift.org/latest/documentation/testing/exit-testing)

## Discussion

The C programming language defines two standard exit codes, `EXIT_SUCCESS` and `EXIT_FAILURE`. Platforms may additionally define their own non-standard exit codes:
```mermaid
block-beta
columns 2
  h_0["<b>Platform</b>"]
  h_1["<b>Header</b>"]
  c_0_0["macOS"]
  c_0_1["\, \"]
  c_1_0["Linux"]
  c_1_1["\, \"]
  c_2_0["FreeBSD"]
  c_2_1["\), \)"]
  c_3_0["OpenBSD"]
  c_3_1["\, \"]
  c_4_0["Windows"]
  c_4_1["\"]
```

| Platform | Header |
|---|---|
| macOS | [\<stdlib.h\>](https://developer.apple.com/library/archive/documentation/System/Conceptual/ManPages_iPhoneOS/man3/_Exit.3.html), [\<sysexits.h\>](https://developer.apple.com/library/archive/documentation/System/Conceptual/ManPages_iPhoneOS/man3/sysexits.3.html) |
| Linux | [\<stdlib.h\>](https://www.kernel.org/doc/man-pages/online/pages/man3/exit.3.html), [\<sysexits.h\>](https://www.kernel.org/doc/man-pages/online/pages/man3/sysexits.h.3head.html) |
| FreeBSD | [\<stdlib.h\>](https://man.freebsd.org/cgi/man.cgi?exit(3)), [\<sysexits.h\>](https://man.freebsd.org/cgi/man.cgi?sysexits(3)) |
| OpenBSD | [\<stdlib.h\>](https://man.openbsd.org/exit.3), [\<sysexits.h\>](https://man.openbsd.org/sysexits.3) |
| Windows | [\<stdlib.h\>](https://learn.microsoft.com/en-us/cpp/c-runtime-library/exit-success-exit-failure) |


On macOS, FreeBSD, OpenBSD, and Windows, the full exit code reported by the process is reported to the parent process. Linux and other POSIX-like systems may only reliably report the low unsigned 8 bits (0–255) of the exit code.
## Failing exit conditions

- [failure](https://docs.swift.org/latest/documentation/testing/exittest/condition/failure)
- [signal(\_:)](https://docs.swift.org/latest/documentation/testing/exittest/condition/signal(_:))