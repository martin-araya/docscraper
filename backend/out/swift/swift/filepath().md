
# filePath()

Produces the complete path to the file in which the macro appears.
```swift
@freestanding(expression) macro filePath<T>() -> T where T : ExpressibleByStringLiteral
```

## Overview

Because `#fileID` doesn’t embed the full path to the source file, unlike `#filePath`, it gives you better privacy and reduces the size of the compiled binary. Avoid using `#filePath` outside of tests, build scripts, or other code that doesn’t become part of the shipping program.
This macro’s value can be changed by `#sourceLocation`, as described in [Line Control Statement](https://docs.swift.org/swift-book/documentation/the-swift-programming-language/statements#Line-Control-Statement) in [The Swift Programming Language](https://docs.swift.org/swift-book/).
## Getting Source Location Information

- [file()](https://docs.swift.org/latest/documentation/swift/file())
- [fileID()](https://docs.swift.org/latest/documentation/swift/fileid())
- [function()](https://docs.swift.org/latest/documentation/swift/function())
- [line()](https://docs.swift.org/latest/documentation/swift/line())
- [column()](https://docs.swift.org/latest/documentation/swift/column())