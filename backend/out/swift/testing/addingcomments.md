
# Adding comments to tests

Add comments to provide useful information about tests.
## Overview

It’s often useful to add comments to code to:
- Provide context or background information about the code’s purpose
- Explain how complex code implemented
- Include details which may be helpful when diagnosing issues

Test code is no different and can benefit from explanatory code comments, but often test issues are shown in places where the source code of the test is unavailable such as in continuous integration (CI) interfaces or in log files.
Seeing comments related to tests in these contexts can help diagnose issues more quickly. Comments can be added to test declarations and the testing library will automatically capture and show them when issues are recorded.
## Add a code comment to a test

To include a comment on a test or suite, write an ordinary Swift code comment immediately before its `@Test` or `@Suite` attribute:
```swift
// Assumes the standard lunch menu includes a taco
@Test func lunchMenu() {
  let foodTruck = FoodTruck(
    menu: .lunch,
    ingredients: [.tortillas, .cheese]
  )
  #expect(foodTruck.menu.contains { $0 is Taco })
}
```

The comment, `` // Assumes the standard lunch menu includes a taco ``, is added to the test.
The following language comment styles are supported:
```mermaid
block-beta
columns 2
  h_0["<b>Syntax</b>"]
  h_1["<b>Style</b>"]
  c_0_0["`` // ... ``"]
  c_0_1["Line comment"]
  c_1_0["`` /// ... ``"]
  c_1_1["Documentation line comment"]
  c_2_0["`` /* ... */ ``"]
  c_2_1["Block comment"]
  c_3_0["`` /** ... */ ``"]
  c_3_1["Documentation block comment"]
```

| Syntax | Style |
|---|---|
| `` // ... `` | Line comment |
| `` /// ... `` | Documentation line comment |
| `` /* ... */ `` | Block comment |
| `` /** ... */ `` | Documentation block comment |


### Comment formatting

Test comments which are automatically added from source code comments preserve their original formatting, including any prefixes like `//` or `/**`. This is because the whitespace and formatting of comments can be meaningful in some circumstances or aid in understanding the comment — for example, when a comment includes an example code snippet or diagram.
## Use test comments effectively

As in normal code, comments on tests are generally most useful when they:
- Add information that isn’t obvious from reading the code
- Provide useful information about the operation or motivation of a test

If a test is related to a bug or issue, consider using the [Bug](https://docs.swift.org/latest/documentation/testing/bug) trait instead of comments. For more information, see [Associating bugs with tests](https://docs.swift.org/latest/documentation/testing/associatingbugs).
## Annotating tests

- [Adding tags to tests](https://docs.swift.org/latest/documentation/testing/addingtags)
- [Associating bugs with tests](https://docs.swift.org/latest/documentation/testing/associatingbugs)
- [Interpreting bug identifiers](https://docs.swift.org/latest/documentation/testing/bugidentifiers)
- [Tag()](https://docs.swift.org/latest/documentation/testing/tag())
- [bug(\_:\_:)](https://docs.swift.org/latest/documentation/testing/trait/bug(_:_:))
- [bug(\_:id:\_:)](https://docs.swift.org/latest/documentation/testing/trait/bug(_:id:_:)-10yf5)
- [bug(\_:id:\_:)](https://docs.swift.org/latest/documentation/testing/trait/bug(_:id:_:)-3vtpl)