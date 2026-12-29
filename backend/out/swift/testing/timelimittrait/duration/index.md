
# TimeLimitTrait.Duration

A type representing the duration of a time limit applied to a test.
```swift
struct Duration
```

## Overview

Use this type to specify a test timeout with [TimeLimitTrait](https://docs.swift.org/latest/documentation/testing/timelimittrait). `TimeLimitTrait` uses this type instead of Swift’s built-in `Duration` type because the testing library doesn’t support high-precision, arbitrarily short durations for test timeouts. The smallest unit of time you can specify in a `Duration` is minutes.