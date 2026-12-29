
# line()

Produces the line number on which it appears.
```swift
@freestanding(expression) macro line<T>() -> T where T : ExpressibleByIntegerLiteral
```

## Overview

This macro’s value can be changed by `#sourceLocation`, as described in [Line Control Statement](https://docs.swift.org/swift-book/documentation/the-swift-programming-language/statements#Line-Control-Statement) in [The Swift Programming Language](https://docs.swift.org/swift-book/).
## Getting Source Location Information

- [file()](https://docs.swift.org/latest/documentation/swift/file())
- [fileID()](https://docs.swift.org/latest/documentation/swift/fileid())
- [filePath()](https://docs.swift.org/latest/documentation/swift/filepath())
- [function()](https://docs.swift.org/latest/documentation/swift/function())
- [column()](https://docs.swift.org/latest/documentation/swift/column())