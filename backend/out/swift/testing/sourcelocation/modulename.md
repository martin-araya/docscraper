
# moduleName

The name of the module containing the source file.
```swift
var moduleName: String { get }
```

## Discussion

The name of the module is derived from this instance’s [fileID](https://docs.swift.org/latest/documentation/testing/sourcelocation/fileid) property. It consists of the substring of the file ID up to the first forward-slash character (`"/"`.) For example, if the value of this instance’s [fileID](https://docs.swift.org/latest/documentation/testing/sourcelocation/fileid) property is `"FoodTruck/WheelTests.swift"`, the module name is `"FoodTruck"`.
The structure of file IDs is described in the documentation for the [#fileID](https://developer.apple.com/documentation/swift/fileID()) macro in the Swift standard library.
## Related Documentation

- [fileID](https://docs.swift.org/latest/documentation/testing/sourcelocation/fileid)
- [fileName](https://docs.swift.org/latest/documentation/testing/sourcelocation/filename)
- [#fileID](https://developer.apple.com/documentation/swift/fileID())