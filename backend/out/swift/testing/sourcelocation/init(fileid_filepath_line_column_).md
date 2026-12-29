
# init(fileID:filePath:line:column:)

Initialize an instance of this type with the specified location details.
```swift
init(fileID: String, filePath: String, line: Int, column: Int)
```

## Parameters

The file ID of the source file, using the format described in the documentation for the [#fileID](https://developer.apple.com/documentation/swift/fileID()) macro in the Swift standard library.
The path to the source file.
The line in the source file. Must be greater than `0`.
The column in the source file. Must be greater than `0`.
## Discussion

`fileID` must not be empty and must be formatted as described in the documentation for [#fileID](https://developer.apple.com/documentation/swift/fileID()).
`line` must be greater than `0`.
`column` must be greater than `0`.