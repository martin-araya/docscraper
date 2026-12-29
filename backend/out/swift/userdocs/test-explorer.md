
# Running and Debugging Tests

View test results in the Test Explorer.
## Overview

View, run, and debug tests that your package containers in the VS Code [Test Explorer](https://code.visualstudio.com/docs/debugtest/testing).
The Test Explorer will list all your [Swift Testing](https://developer.apple.com/xcode/swift-testing/) and [XCTest](https://developer.apple.com/documentation/xctest) tests. These tests are grouped by package, then test target, and finally, by XCTestCase class. From the Test Explorer, you can initiate a test run, debug a test run, and if you have already opened a file, you can quickly jump to the source code for a test.
## Run Tests with Coverage

Test coverage is a measurement of how much of your code is tested by your tests. It defines how many lines of code were actually run when you ran your tests and how many were not. When a line of code is not run by your tests it will not have been tested and perhaps you need to extend your tests.
The Swift extension integrates with VS Code’s Code Coverage APIs to record what code has been hit or missed by your tests.
Once you’ve performed a code coverage run a coverage report will be displayed in a section of the primary side bar. This report lists all the source files in your project and what percentage of lines were hit by tests. You can click on each file to open that file in the code editor. If you close the report you can always get it back by running the command `` Test: Open Coverage ``.
After generating code coverage lines numbers in covered files will be coloured red or green depending on if they ran during the test run. Hovering over the line numbers shows how many times each line was run. Hitting the “Toggle Inline Coverage” link that appears when hovering over the line numbers will keep this information visible.
## Features

- [Automatic Task Creation](https://docs.swift.org/latest/documentation/userdocs/automatic-task-creation)
- [Debugging](https://docs.swift.org/latest/documentation/userdocs/debugging)
- [Language Features](https://docs.swift.org/latest/documentation/userdocs/language-features)
- [Swift Project View](https://docs.swift.org/latest/documentation/userdocs/project-view)
- [Documentation Live Preview](https://docs.swift.org/latest/documentation/userdocs/docc-live-preview)