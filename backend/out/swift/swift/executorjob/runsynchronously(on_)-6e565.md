
# runSynchronously(on:)

Run this job on the passed in task executor.
```swift
func runSynchronously(on executor: UnownedTaskExecutor)
```

## Parameters

The executor this job will be run on.
## Discussion

This operation runs the job on the calling thread and *blocks* until the job completes. The intended use of this method is for an executor to determine when and where it wants to run the job and then call this method on it.
The passed in executor reference is used to establish the executor context for the job, and should be the same executor as the one semantically calling the `runSynchronously` method.
This operation consumes the job, preventing it accidental use after it has been run.
Converting a `ExecutorJob` to an [UnownedJob](https://docs.swift.org/latest/documentation/swift/unownedjob) and invoking \`\`UnownedJob/runSynchronously(\_:)\` on it multiple times is undefined behavior, as a job can only ever be run once, and must not be accessed after it has been run.
[runSynchronously(isolatedTo:taskExecutor:)](https://docs.swift.org/latest/documentation/swift/executorjob/runsynchronously(isolatedto:taskexecutor:))