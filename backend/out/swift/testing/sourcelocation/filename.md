
# fileName

The name of the source file.
```swift
var fileName: String { get }
```

## Discussion

The name of the source file is derived from this instance’s [fileID](https://docs.swift.org/latest/documentation/testing/sourcelocation/fileid) property. It consists of the substring of the file ID after the last forward-slash character (`"/"`.) For example, if the value of this instance’s [fileID](https://docs.swift.org/latest/documentation/testing/sourcelocation/fileid) property is `"FoodTruck/WheelTests.swift"`, the file name is `"WheelTests.swift"`.
The structure of file IDs is described in the documentation for [#fileID](https://developer.apple.com/documentation/swift/fileID()) in the Swift standard library.
## Related Documentation

- [fileID](https://docs.swift.org/latest/documentation/testing/sourcelocation/fileid)
- [moduleName](https://docs.swift.org/latest/documentation/testing/sourcelocation/modulename)