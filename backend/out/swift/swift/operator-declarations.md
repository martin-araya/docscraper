
# Operator Declarations

Work with prefix, postfix, and infix operators.
## Overview

The tables below list the operators declared by the Swift standard library. For more information about operation declarations, see [Operator Declaration](https://docs.swift.org/swift-book/documentation/the-swift-programming-language/declarations/#Operator-Declaration) in [The Swift Programming Language](https://docs.swift.org/swift-book/).
The prefix operators are as follows:
```mermaid
block-beta
columns 2
  h_0["<b>Operator</b>"]
  h_1["<b>Description</b>"]
  c_0_0["`!`"]
  c_0_1["Logical NOT"]
  c_1_0["`.!`"]
  c_1_1["Pointwise logical NOT"]
  c_2_0["`~`"]
  c_2_1["Bitwise NOT"]
  c_3_0["`+`"]
  c_3_1["Unary plus"]
  c_4_0["`-`"]
  c_4_1["Unary minus"]
  c_5_0["`..<`"]
  c_5_1["Half-open range"]
  c_6_0["`...`"]
  c_6_1["Closed range"]
```

| Operator | Description |
|---|---|
| `!` | Logical NOT |
| `.!` | Pointwise logical NOT |
| `~` | Bitwise NOT |
| `+` | Unary plus |
| `-` | Unary minus |
| `..<` | Half-open range |
| `...` | Closed range |


The postfix operators are as follows:
```mermaid
block-beta
columns 2
  h_0["<b>Operator</b>"]
  h_1["<b>Description</b>"]
  c_0_0["`...`"]
  c_0_1["Range"]
```

| Operator | Description |
|---|---|
| `...` | Range |


The infix operators are grouped below by precedence group in decreasing order of precedence. If you declare a new operator without specifying a precedence group, it is a member of the `DefaultPrecedence` precedence group. `DefaultPrecedence` has no associativity and a precedence immediately higher than `TernaryPrecedence`.
The `BitwiseShiftPrecedence` group, which isn’t associative, contains the following infix operators:
```mermaid
block-beta
columns 2
  h_0["<b>Operator</b>"]
  h_1["<b>Description</b>"]
  c_0_0["`<<`"]
  c_0_1["Bitwise left shift"]
  c_1_0["`>>`"]
  c_1_1["Bitwise right shift"]
  c_2_0["`&<<`"]
  c_2_1["Bitwise left shift, ignoring overflow"]
  c_3_0["`&>>`"]
  c_3_1["Bitwise right shift, ignoring overflow"]
```

| Operator | Description |
|---|---|
| `<<` | Bitwise left shift |
| `>>` | Bitwise right shift |
| `&<<` | Bitwise left shift, ignoring overflow |
| `&>>` | Bitwise right shift, ignoring overflow |


The `MultiplicationPrecedence` group, which is left associative, contains the following infix operators:
```mermaid
block-beta
columns 2
  h_0["<b>Operator</b>"]
  h_1["<b>Description</b>"]
  c_0_0["`*`"]
  c_0_1["Multiply"]
  c_1_0["`/`"]
  c_1_1["Divide"]
  c_2_0["`%`"]
  c_2_1["Remainder"]
  c_3_0["`&`"]
  c_3_1["Bitwise AND"]
  c_4_0["`&*`"]
  c_4_1["Multiply with overflow"]
```

| Operator | Description |
|---|---|
| `*` | Multiply |
| `/` | Divide |
| `%` | Remainder |
| `&` | Bitwise AND |
| `&*` | Multiply with overflow |


The `AdditionPrecedence` group, which is left associative, contains the following infix operators:
```mermaid
block-beta
columns 2
  h_0["<b>Operator</b>"]
  h_1["<b>Description</b>"]
  c_0_0["`+`"]
  c_0_1["Add"]
  c_1_0["`-`"]
  c_1_1["Subtract"]
  c_2_0["`\|`"]
  c_2_1["Bitwise OR"]
  c_3_0["`^`"]
  c_3_1["Bitwise XOR"]
  c_4_0["`&+`"]
  c_4_1["Add with overflow"]
  c_5_0["`&-`"]
  c_5_1["Subtract with overflow"]
```

| Operator | Description |
|---|---|
| `+` | Add |
| `-` | Subtract |
| `\ | ` | Bitwise OR |
| `^` | Bitwise XOR |
| `&+` | Add with overflow |
| `&-` | Subtract with overflow |


The `RangeFormationPrecedence` group, which isn’t associative, contains the following infix operators:
```mermaid
block-beta
columns 2
  h_0["<b>Operator</b>"]
  h_1["<b>Description</b>"]
  c_0_0["`..<`"]
  c_0_1["Half-open range"]
  c_1_0["`...`"]
  c_1_1["Closed range"]
```

| Operator | Description |
|---|---|
| `..<` | Half-open range |
| `...` | Closed range |


The `CastingPrecedence` group, which is left associative, contains the following infix operators:
```mermaid
block-beta
columns 2
  h_0["<b>Operator</b>"]
  h_1["<b>Description</b>"]
  c_0_0["`is`"]
  c_0_1["Type check"]
  c_1_0["`as`, `as?`, and `as!`"]
  c_1_1["Type cast"]
```

| Operator | Description |
|---|---|
| `is` | Type check |
| `as`, `as?`, and `as!` | Type cast |


The `NilCoalescingPrecedence` group, which is right associative, contains the following infix operators:
```mermaid
block-beta
columns 2
  h_0["<b>Operator</b>"]
  h_1["<b>Description</b>"]
  c_0_0["`??`"]
  c_0_1["Nil coalescing"]
```

| Operator | Description |
|---|---|
| `??` | Nil coalescing |


The `ComparisonPrecedence` group, which isn’t associative, contains the following infix operators:
```mermaid
block-beta
columns 2
  h_0["<b>Operator</b>"]
  h_1["<b>Description</b>"]
  c_0_0["`<`"]
  c_0_1["Less than"]
  c_1_0["`<=`"]
  c_1_1["Less than or equal"]
  c_2_0["`>`"]
  c_2_1["Greater than"]
  c_3_0["`>=`"]
  c_3_1["Greater than or equal"]
  c_4_0["`==`"]
  c_4_1["Equal"]
  c_5_0["`!=`"]
  c_5_1["Not equal"]
  c_6_0["`===`"]
  c_6_1["Identical"]
  c_7_0["`!==`"]
  c_7_1["Not identical"]
  c_8_0["`~=`"]
  c_8_1["Pattern match"]
  c_9_0["`.<`"]
  c_9_1["Pointwise less than"]
  c_10_0["`.<=`"]
  c_10_1["Pointwise less than or equal"]
  c_11_0["`.>`"]
  c_11_1["Pointwise greater than"]
  c_12_0["`.>=`"]
  c_12_1["Pointwise greater than or equal"]
  c_13_0["`.==`"]
  c_13_1["Pointwise equal"]
  c_14_0["`.!=`"]
  c_14_1["Pointwise not equal"]
```

| Operator | Description |
|---|---|
| `<` | Less than |
| `<=` | Less than or equal |
| `>` | Greater than |
| `>=` | Greater than or equal |
| `==` | Equal |
| `!=` | Not equal |
| `===` | Identical |
| `!==` | Not identical |
| `~=` | Pattern match |
| `.<` | Pointwise less than |
| `.<=` | Pointwise less than or equal |
| `.>` | Pointwise greater than |
| `.>=` | Pointwise greater than or equal |
| `.==` | Pointwise equal |
| `.!=` | Pointwise not equal |


The `LogicalConjunctionPrecedence` group, which is left associative, contains the following infix operators:
```mermaid
block-beta
columns 2
  h_0["<b>Operator</b>"]
  h_1["<b>Description</b>"]
  c_0_0["`&&`"]
  c_0_1["Logical AND"]
  c_1_0["`.&`"]
  c_1_1["Pointwise bitwise AND"]
```

| Operator | Description |
|---|---|
| `&&` | Logical AND |
| `.&` | Pointwise bitwise AND |


The `LogicalDisjunctionPrecedence` group, which is left associative, contains the following infix operators:
```mermaid
block-beta
columns 2
  h_0["<b>Operator</b>"]
  h_1["<b>Description</b>"]
  c_0_0["`\|\|`"]
  c_0_1["Logical OR"]
  c_1_0["`.\|`"]
  c_1_1["Pointwise bitwise OR"]
  c_2_0["`.^`"]
  c_2_1["Pointwise bitwise XOR"]
```

| Operator | Description |
|---|---|
| `\ | \ | ` | Logical OR |
| `.\ | ` | Pointwise bitwise OR |
| `.^` | Pointwise bitwise XOR |


The `TernaryPrecedence` group, which is right associative, contains the following infix operators:
```mermaid
block-beta
columns 2
  h_0["<b>Operator</b>"]
  h_1["<b>Description</b>"]
  c_0_0["`?` `:`"]
  c_0_1["Ternary conditional"]
```

| Operator | Description |
|---|---|
| `?` `:` | Ternary conditional |


The `AssignmentPrecedence` group, which is right associative, contain the following infix operators:
```mermaid
block-beta
columns 2
  h_0["<b>Operator</b>"]
  h_1["<b>Description</b>"]
  c_0_0["`=`"]
  c_0_1["Assign"]
  c_1_0["`*=`"]
  c_1_1["Multiply and assign"]
  c_2_0["`/=`"]
  c_2_1["Divide and assign"]
  c_3_0["`%=`"]
  c_3_1["Remainder and assign"]
  c_4_0["`+=`"]
  c_4_1["Add and assign"]
  c_5_0["`-=`"]
  c_5_1["Subtract and assign"]
  c_6_0["`<<=`"]
  c_6_1["Left bit shift and assign"]
  c_7_0["`>>=`"]
  c_7_1["Right bit shift and assign"]
  c_8_0["`&=`"]
  c_8_1["Bitwise AND and assign"]
  c_9_0["`\|=`"]
  c_9_1["Bitwise OR and assign"]
  c_10_0["`^=`"]
  c_10_1["Bitwise XOR and assign"]
  c_11_0["`&*=`"]
  c_11_1["Multiply with overflow and assign"]
  c_12_0["`&+=`"]
  c_12_1["Add with overflow and assign"]
  c_13_0["`&-=`"]
  c_13_1["Subtract with overflow and assign"]
  c_14_0["`&<<=`"]
  c_14_1["Left bit shift ignoring overflow and assign"]
  c_15_0["`&>>=`"]
  c_15_1["Right bit shift ignoring overflow and assign"]
  c_16_0["`.&=`"]
  c_16_1["Pointwise bitwise AND and assign"]
  c_17_0["`.\|=`"]
  c_17_1["Pointwise bitwise OR and assign"]
  c_18_0["`.^=`"]
  c_18_1["Pointwise bitwise XOR and assign"]
```

| Operator | Description |
|---|---|
| `=` | Assign |
| `*=` | Multiply and assign |
| `/=` | Divide and assign |
| `%=` | Remainder and assign |
| `+=` | Add and assign |
| `-=` | Subtract and assign |
| `<<=` | Left bit shift and assign |
| `>>=` | Right bit shift and assign |
| `&=` | Bitwise AND and assign |
| `\ | =` | Bitwise OR and assign |
| `^=` | Bitwise XOR and assign |
| `&*=` | Multiply with overflow and assign |
| `&+=` | Add with overflow and assign |
| `&-=` | Subtract with overflow and assign |
| `&<<=` | Left bit shift ignoring overflow and assign |
| `&>>=` | Right bit shift ignoring overflow and assign |
| `.&=` | Pointwise bitwise AND and assign |
| `.\ | =` | Pointwise bitwise OR and assign |
| `.^=` | Pointwise bitwise XOR and assign |


## Programming tasks

- [Input and Output](https://docs.swift.org/latest/documentation/swift/input-and-output)
- [Debugging and Reflection](https://docs.swift.org/latest/documentation/swift/debugging-and-reflection)
- [Macros](https://docs.swift.org/latest/documentation/swift/macros)
- [Concurrency](https://docs.swift.org/latest/documentation/swift/concurrency)
- [Key-Path Expressions](https://docs.swift.org/latest/documentation/swift/key-path-expressions)
- [Manual Memory Management](https://docs.swift.org/latest/documentation/swift/manual-memory-management)
- [Type Casting and Existential Types](https://docs.swift.org/latest/documentation/swift/type-casting-and-existential-types)