
# checkIsolated()

Last resort “fallback” isolation check, called when the concurrency runtime is comparing executors e.g. during [assumeIsolated(\_:file:line:)](https://docs.swift.org/latest/documentation/swift/actor/assumeisolated(_:file:line:)) and is unable to prove serial equivalence between the expected (this object), and the current executor.
```swift
func checkIsolated()
```

## Discussion

During executor comparison, the Swift concurrency runtime attempts to compare current and expected executors in a few ways (including “complex” equality between executors (see [isSameExclusiveExecutionContext(other:)](https://docs.swift.org/latest/documentation/swift/serialexecutor/issameexclusiveexecutioncontext(other:))), and if all those checks fail, this method is invoked on the expected executor.
This method MUST crash if it is unable to prove that the current execution context belongs to this executor. At this point usual executor comparison would have already failed, though the executor may have some external tracking of threads it owns, and may be able to prove isolation nevertheless.
A default implementation is provided that unconditionally crashes the program, and prevents calling code from proceeding with potentially not thread-safe execution.
This method must crash and halt program execution if unable to prove the isolation of the calling context.