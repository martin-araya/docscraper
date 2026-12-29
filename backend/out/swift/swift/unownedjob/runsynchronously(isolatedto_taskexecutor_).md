
# runSynchronously(isolatedTo:taskExecutor:)

Run this job isolated to the passed in serial executor, while executing it on the specified task executor.
```swift
func runSynchronously(isolatedTo serialExecutor: UnownedSerialExecutor, taskExecutor: UnownedTaskExecutor)
```

## Parameters

The executor this job will be semantically running on.
The task executor this job will be run on.
## Discussion

This operation runs the job on the calling thread and *blocks* until the job completes. The intended use of this method is for an executor to determine when and where it wants to run the job and then call this method on it.
The passed in executor reference is used to establish the executor context for the job, and should be the same executor as the one semantically calling the `runSynchronously` method.
This operation consumes the job, preventing it accidental use after it has been run.
Converting a `ExecutorJob` to an [UnownedJob](https://docs.swift.org/latest/documentation/swift/unownedjob) and invoking \`\`UnownedJob/runSynchronously(isolatedTo:taskExecutor:)\` on it multiple times is undefined behavior, as a job can only ever be run once, and must not be accessed after it has been run.
[runSynchronously(on:)](https://docs.swift.org/latest/documentation/swift/unownedjob/runsynchronously(on:)-o1nb)
[runSynchronously(on:)](https://docs.swift.org/latest/documentation/swift/unownedjob/runsynchronously(on:)-4eaxu)