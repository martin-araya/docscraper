
# API Guidelines

Design Swift APIs that prioritize clarity at the point of use through effective naming and consistent conventions.
## Overview

Delivering a clear, consistent developer experience when writing Swift code is largely defined by the names and idioms that appear in APIs. These design guidelines explain how to make sure that your code feels like a part of the larger Swift ecosystem.
- **Clarity at the point of use** is your most important goal. Entities such as methods and properties are declared only once but *used* repeatedly.  Design APIs to make those uses clear and concise.  When evaluating a design, reading a declaration is seldom sufficient; always examine a use case to make sure it looks clear in context.
- **Clarity is more important than brevity.**  Although Swift code can be compact, it is a *non-goal* to enable the smallest possible code with the fewest characters. Brevity in Swift code, where it occurs, is a side-effect of the strong type system and features that naturally reduce boilerplate.
- **Write a documentation comment** for every declaration. Insights gained by writing documentation can have a profound impact on your design, so don’t put it off.

 If you are having trouble describing your API’s functionality in simple terms, **you may have designed the wrong API.**