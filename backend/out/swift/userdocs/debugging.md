
# Debugging

Debug your Swift executables using LLDB.
## Overview

When you open a Swift package (a directory containing a `Package.swift` file), the extension automatically generates build tasks and launch configurations for each executable within the package. Additionally, if the package includes tests, the extension creates a configuration specifically designed to run those tests. These configurations all leverage the CodeLLDB extension as the debugger of choice.
Debugging workflows are common to all VS Code extensions. See the [VS Code documentation about testing](https://code.visualstudio.com/docs/debugtest/testing) for a more in-depth overview.
Debugging works best when using a version of the Swift toolchain 6.0 or higher.
Use the **Run \> Start Debugging** menu item to run an executable and start debugging. If you have multiple launch configurations you can choose which launch configuration to use in the debugger view.
## Launch Configurations

The Swift extension will automatically generate launch configurations for all of your executable products. You can customize these configurations via the `.vscode/launch.json` file in your workspace to add environment variables, arguments, etc.
Each generated launch configuration will have the `"type"` set to `"swift"`. The properties for the swift launch configuration match the ones [provided by lldb-dap](https://marketplace.visualstudio.com/items?itemName=llvm-vs-code-extensions.lldb-dap). You can use code completion in VS Code to help with adding properties to your launch configuration.
### Launching an Executable

The most basic launch configuration uses the `"launch"` request and provides a program that will be debugged. For example:
```javascript
{
    "label": "Debug my-executable", // Human readable name for the configuration
    "type": "swift",                // All Swift launch configurations use the same type
    "request": "launch",            // Launch an executable
    "program": "${workspaceFolder}/.build/debug/my-executable"
}
```

The `program` property supports a `${binPath}` variable that resolves to the relative path from the build directory to the binary output directory. This is useful because the binary output location can vary depending on the Swift build system in use (e.g. `.build/debug` vs `.build/out/Products/Debug`):
```javascript
{
    "label": "Debug my-executable",
    "type": "swift",
    "request": "launch",
    "program": "${workspaceFolder}/.build/${binPath}/my-executable",
    "configuration": "debug"
}
```

For SwiftPM based projects, you may specify a `target` and `configuration` instead of a `program` to make your debug configurations shareable between different developers on different platforms:
```javascript
{
    "label": "Debug my-executable", // Human readable name for the configuration
    "type": "swift",                // All Swift launch configurations use the same type
    "request": "launch",            // Launch an executable
    "target": "my-executable",
    "configuration": "debug"
}
```

There are many more options that you can specify which will alter the behavior of the debugger:
```mermaid
block-beta
columns 3
  h_0["<b>Parameter</b>"]
  h_1["<b>Type</b>"]
  h_2["<b>Description</b>"]
  c_0_0["program"]
  c_0_1["string"]
  c_0_2["Path to the executable to launch."]
  c_1_0["target"]
  c_1_1["string"]
  c_1_2["Name of the target to launch. Only available in SwiftPM projects."]
  c_2_0["configuration"]
  c_2_1["string"]
  c_2_2["Configuration used to build the target (debug or release). Only available in SwiftPM projects."]
  c_3_0["args"]
  c_3_1["\(string\)"]
  c_3_2["An array of command line argument strings to be passed to the program being launched."]
  c_4_0["cwd"]
  c_4_1["string"]
  c_4_2["The program working directory."]
  c_5_0["env"]
  c_5_1["dictionary"]
  c_5_2["Environment variables to set when launching the program. The format of each environment variable string is “VAR=VALUE..."]
  c_6_0["stopOnEntry"]
  c_6_1["boolean"]
  c_6_2["Whether to stop program immediately after launching."]
  c_7_0["runInTerminal"]
  c_7_1["boolean"]
  c_7_2["Launch the program inside an integrated terminal in the IDE. Useful for debugging interactive command line programs."]
  c_8_0["initCommands"]
  c_8_1["\(string\)"]
  c_8_2["Initialization commands executed upon debugger startup."]
  c_9_0["preRunCommands"]
  c_9_1["\(string\)"]
  c_9_2["Commands executed just before the program is launched."]
  c_10_0["postRunCommands"]
  c_10_1["\(string\)"]
  c_10_2["Commands executed just as soon as the program is successfully launched when it’s in a stopped state prior to any auto..."]
  c_11_0["launchCommands"]
  c_11_1["\(string\)"]
  c_11_2["Custom commands that are executed instead of launching a process. A target will be created with the launch arguments ..."]
  c_12_0["stopCommands"]
  c_12_1["\(string\)"]
  c_12_2["Commands executed each time the program stops."]
  c_13_0["exitCommands"]
  c_13_1["\(string\)"]
  c_13_2["Commands executed when the program exits."]
  c_14_0["terminateCommands"]
  c_14_1["\(string\)"]
  c_14_2["Commands executed when the debugging session ends."]
```

| Parameter | Type | Description |
|---|---|---|
| program | string | Path to the executable to launch. |
| target | string | Name of the target to launch. Only available in SwiftPM projects. |
| configuration | string | Configuration used to build the target (debug or release). Only available in SwiftPM projects. |
| args | \[string\] | An array of command line argument strings to be passed to the program being launched. |
| cwd | string | The program working directory. |
| env | dictionary | Environment variables to set when launching the program. The format of each environment variable string is “VAR=VALUE” for environment variables with values or just “VAR” for environment variables with no values. |
| stopOnEntry | boolean | Whether to stop program immediately after launching. |
| runInTerminal | boolean | Launch the program inside an integrated terminal in the IDE. Useful for debugging interactive command line programs. |
| initCommands | \[string\] | Initialization commands executed upon debugger startup. |
| preRunCommands | \[string\] | Commands executed just before the program is launched. |
| postRunCommands | \[string\] | Commands executed just as soon as the program is successfully launched when it’s in a stopped state prior to any automatic continuation. |
| launchCommands | \[string\] | Custom commands that are executed instead of launching a process. A target will be created with the launch arguments prior to executing these commands. The commands may optionally create a new target and must perform a launch. A valid process must exist after these commands complete or the "launch" will fail. Launch the process with "process launch -s" to make the process to at the entry point since lldb-dap will auto resume if necessary. |
| stopCommands | \[string\] | Commands executed each time the program stops. |
| exitCommands | \[string\] | Commands executed when the program exits. |
| terminateCommands | \[string\] | Commands executed when the debugging session ends. |


### Attaching to a Process

You can attach to an existing process by using the `"attach"` request and providing one or both of a `"program"` or `"pid"` to attach to:
```javascript
{
    "label": "Debug my-executable", // Human readable name for the configuration
    "type": "swift",                // All Swift launch configurations use the same type
    "request": "attach",            // Attach to a process
    "program": "${workspaceFolder}/.build/debug/my-executable",
    "pid": "${command:pickProcess}"
}
```

The options for attach requests are mostly the same as the launch request with the addition of the following:
```mermaid
block-beta
columns 3
  h_0["<b>Parameter</b>"]
  h_1["<b>Type</b>"]
  h_2["<b>Description</b>"]
  c_0_0["program"]
  c_0_1["string"]
  c_0_2["Path to the executable to attach to. This value is optional but can help to resolve breakpoints prior the attaching t..."]
  c_1_0["pid"]
  c_1_1["number"]
  c_1_2["The process id of the process you wish to attach to. If `pid` is omitted, the debugger will attempt to attach to the ..."]
  c_2_0["waitFor"]
  c_2_1["boolean"]
  c_2_2["Wait for the process to launch."]
  c_3_0["attachCommands"]
  c_3_1["\(string\)"]
  c_3_2["LLDB commands that will be executed after `preRunCommands` which take place of the code that normally does the attach..."]
```

| Parameter | Type | Description |
|---|---|---|
| program | string | Path to the executable to attach to. This value is optional but can help to resolve breakpoints prior the attaching to the program. |
| pid | number | The process id of the process you wish to attach to. If `pid` is omitted, the debugger will attempt to attach to the program by finding a process whose file name matches the file name from `program`. Setting this value to `${command:pickMyProcess}` will allow interactive process selection in the IDE. |
| waitFor | boolean | Wait for the process to launch. |
| attachCommands | \[string\] | LLDB commands that will be executed after `preRunCommands` which take place of the code that normally does the attach. The commands can create a new target and attach or launch it however desired. This allows custom launch and attach configurations. Core files can use `` target create --core /path/to/core `` to attach to core files. |


## Features

- [Automatic Task Creation](https://docs.swift.org/latest/documentation/userdocs/automatic-task-creation)
- [Language Features](https://docs.swift.org/latest/documentation/userdocs/language-features)
- [Swift Project View](https://docs.swift.org/latest/documentation/userdocs/project-view)
- [Running and Debugging Tests](https://docs.swift.org/latest/documentation/userdocs/test-explorer)
- [Documentation Live Preview](https://docs.swift.org/latest/documentation/userdocs/docc-live-preview)