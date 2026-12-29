
# Prefer #fileID in production

If your API will run in production, prefer `#fileID` over alternatives.
## Overview

`#fileID` saves space and protects developers’ privacy. Use `#filePath` in APIs that are never run by end users (such as test helpers and scripts) if the full path will simplify development workflows or be used for file I/O. Use `#file` to preserve source compatibility with Swift 5.2 or earlier.
## Conventions — Parameters

- [Choose parameter names to serve documentation](https://docs.swift.org/latest/documentation/apiguidelines/parameter-names-for-documentation)
- [Take advantage of defaulted parameters](https://docs.swift.org/latest/documentation/apiguidelines/defaulted-parameters)
- [Locate parameters with defaults toward the end](https://docs.swift.org/latest/documentation/apiguidelines/default-parameter-order)