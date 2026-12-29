
# Tracking implementation status

Compare compiler and language feature support in Embedded Swift to standard Swift.
## Embedded Swift Language Features

```mermaid
block-beta
columns 2
  h_0["<b>**Language Feature**</b>"]
  h_1["<b>**Currently Supported In Embedded Swift**</b>"]
  c_0_0["*Anything not listed below*"]
  c_0_1["Yes"]
  c_1_0["Library Evolution (resilience)"]
  c_1_1["No, intentionally unsupported long-term"]
  c_2_0["Objective-C interoperability"]
  c_2_1["No, intentionally unsupported long-term"]
  c_3_0["Non-WMO builds"]
  c_3_1["No, intentionally unsupported long-term (WMO should be used)"]
  c_4_0["Existentials (values of protocol types)"]
  c_4_1["Yes, with some restrictions. See Working with existentials"]
  c_5_0["Any"]
  c_5_1["Yes"]
  c_6_0["AnyObject"]
  c_6_1["Yes"]
  c_7_0["Metatypes"]
  c_7_1["Yes"]
  c_8_0["Untyped throwing"]
  c_8_1["Yes"]
  c_9_0["Weak references, unowned references"]
  c_9_1["No, not yet supported"]
  c_10_0["Non-final generic class methods"]
  c_10_1["No, intentionally unsupported long-term, see Restricting non-final generic methods"]
  c_11_0["Parameter packs (variadic generics)"]
  c_11_1["No, not yet supported"]
```

| **Language Feature** | **Currently Supported In Embedded Swift** |
|---|---|
| *Anything not listed below* | Yes |
| Library Evolution (resilience) | No, intentionally unsupported long-term |
| Objective-C interoperability | No, intentionally unsupported long-term |
| Non-WMO builds | No, intentionally unsupported long-term (WMO should be used) |
| Existentials (values of protocol types) | Yes, with some restrictions. See [Working with existentials](https://docs.swift.org/latest/documentation/embeddedswift/existentials) |
| Any | Yes |
| AnyObject | Yes |
| Metatypes | Yes |
| Untyped throwing | Yes |
| Weak references, unowned references | No, not yet supported |
| Non-final generic class methods | No, intentionally unsupported long-term, see [Restricting non-final generic methods](https://docs.swift.org/latest/documentation/embeddedswift/nonfinalgenericmethods) |
| Parameter packs (variadic generics) | No, not yet supported |


## Embedded Standard Library Breakdown

This status table describes which of the following standard library features can be used in Embedded Swift:
```mermaid
block-beta
columns 2
  h_0["<b>**Swift Standard Library Feature**</b>"]
  h_1["<b>**Currently Supported In Embedded Swift?**</b>"]
  c_0_0["Array (dynamic heap-allocated container)"]
  c_0_1["Yes"]
  c_1_0["Array slices"]
  c_1_1["Yes"]
  c_2_0["assert, precondition, fatalError"]
  c_2_1["Partial, only StaticStrings can be used as a failure message"]
  c_3_0["Bool, Integer types, Float types"]
  c_3_1["Yes"]
  c_4_0["Codable, Encodable, Decodable"]
  c_4_1["No, intentionally unsupported long term"]
  c_5_0["Collection + related protocols"]
  c_5_1["Yes"]
  c_6_0["Collection algorithms (sort, reverse)"]
  c_6_1["Yes"]
  c_7_0["CustomStringConvertible, CustomDebugStringConvertible"]
  c_7_1["Yes, except those that require reflection (for example, Array’s .description)"]
  c_8_0["Dictionary (dynamic heap-allocated container)"]
  c_8_1["Yes"]
  c_9_0["Floating-point conversion to string"]
  c_9_1["Yes"]
  c_10_0["Floating-point parsing"]
  c_10_1["Yes"]
  c_11_0["FixedWidthInteger + related protocols"]
  c_11_1["Yes"]
  c_12_0["Hashable, Equatable, Comparable protocols"]
  c_12_1["Yes"]
  c_13_0["InputStream, OutputStream"]
  c_13_1["No"]
  c_14_0["Integer conversion to string"]
  c_14_1["Yes"]
  c_15_0["Integer parsing"]
  c_15_1["Yes"]
  c_16_0["KeyPaths"]
  c_16_1["Partial (only compile-time constant key paths to stored properties supported, only usable in MemoryLayout and UnsafeP..."]
  c_17_0["Lazy collections"]
  c_17_1["Yes"]
  c_18_0["ManagedBuffer"]
  c_18_1["Yes"]
  c_19_0["Mirror (runtime reflection)"]
  c_19_1["No, intentionally unsupported long-term"]
  c_20_0["Objective-C bridging"]
  c_20_1["No, intentionally unsupported long-term"]
  c_21_0["Optional"]
  c_21_1["Yes"]
  c_22_0["print / debugPrint"]
  c_22_1["Partial (only String, string interpolation, StaticStrings, integers, pointers and booleans, and custom types that are..."]
  c_23_0["Range, ClosedRange, Stride"]
  c_23_1["Yes"]
  c_24_0["Result"]
  c_24_1["Yes"]
  c_25_0["Set (dynamic heap-allocated container)"]
  c_25_1["Yes"]
  c_26_0["SIMD types"]
  c_26_1["Yes"]
  c_27_0["StaticString"]
  c_27_1["Yes"]
  c_28_0["String (dynamic)"]
  c_28_1["Yes"]
  c_29_0["String interpolations"]
  c_29_1["Partial (only strings, integers, booleans, and custom types that are CustomStringConvertible can be interpolated)"]
  c_30_0["Unicode"]
  c_30_1["Yes"]
  c_31_0["Unsafe\(Mutable\)\(Raw\)\(Buffer\)Pointer"]
  c_31_1["Yes"]
  c_32_0["VarArgs"]
  c_32_1["Yes"]
```

| **Swift Standard Library Feature** | **Currently Supported In Embedded Swift?** |
|---|---|
| Array (dynamic heap-allocated container) | Yes |
| Array slices | Yes |
| assert, precondition, fatalError | Partial, only StaticStrings can be used as a failure message |
| Bool, Integer types, Float types | Yes |
| Codable, Encodable, Decodable | No, intentionally unsupported long term |
| Collection + related protocols | Yes |
| Collection algorithms (sort, reverse) | Yes |
| CustomStringConvertible, CustomDebugStringConvertible | Yes, except those that require reflection (for example, Array’s .description) |
| Dictionary (dynamic heap-allocated container) | Yes |
| Floating-point conversion to string | Yes |
| Floating-point parsing | Yes |
| FixedWidthInteger + related protocols | Yes |
| Hashable, Equatable, Comparable protocols | Yes |
| InputStream, OutputStream | No |
| Integer conversion to string | Yes |
| Integer parsing | Yes |
| KeyPaths | Partial (only compile-time constant key paths to stored properties supported, only usable in MemoryLayout and UnsafePointer APIs) |
| Lazy collections | Yes |
| ManagedBuffer | Yes |
| Mirror (runtime reflection) | No, intentionally unsupported long-term |
| Objective-C bridging | No, intentionally unsupported long-term |
| Optional | Yes |
| print / debugPrint | Partial (only String, string interpolation, StaticStrings, integers, pointers and booleans, and custom types that are CustomStringConvertible) |
| Range, ClosedRange, Stride | Yes |
| Result | Yes |
| Set (dynamic heap-allocated container) | Yes |
| SIMD types | Yes |
| StaticString | Yes |
| String (dynamic) | Yes |
| String interpolations | Partial (only strings, integers, booleans, and custom types that are CustomStringConvertible can be interpolated) |
| Unicode | Yes |
| Unsafe\[Mutable\]\[Raw\]\[Buffer\]Pointer | Yes |
| VarArgs | Yes |


## Non-stdlib Features

This status table describes which of the following Swift features can be used in Embedded Swift:
```mermaid
block-beta
columns 2
  h_0["<b>**Swift Feature**</b>"]
  h_1["<b>**Currently Supported In Embedded Swift?**</b>"]
  c_0_0["Synchronization module"]
  c_0_1["Yes"]
  c_1_0["Swift Concurrency"]
  c_1_1["Partial, experimental (basics of actors and tasks work in single-threaded concurrency mode)"]
  c_2_0["C interop"]
  c_2_1["Yes"]
  c_3_0["C++ interop"]
  c_3_1["Partial, interoperability libraries are not built yet"]
  c_4_0["ObjC interop"]
  c_4_1["No, intentionally unsupported long-term"]
  c_5_0["Library Evolution"]
  c_5_1["No, intentionally unsupported long-term"]
```

| **Swift Feature** | **Currently Supported In Embedded Swift?** |
|---|---|
| Synchronization module | Yes |
| Swift Concurrency | Partial, experimental (basics of actors and tasks work in single-threaded concurrency mode) |
| C interop | Yes |
| C++ interop | Partial, interoperability libraries are not built yet |
| ObjC interop | No, intentionally unsupported long-term |
| Library Evolution | No, intentionally unsupported long-term |


## Compiler development and details

- [Exploring Embedded Swift’s ABI](https://docs.swift.org/latest/documentation/embeddedswift/abi)