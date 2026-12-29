
# Adding Images to Your Content

Elevate your content’s visual appeal by adding images.
## Overview

DocC extends Markdown’s image support so you can provide appearance and display scale-aware versions of an image. You use specific components to create image filenames, and DocC uses the most appropriate version of the image when displaying your documentation.
```mermaid
block-beta
columns 2
  h_0["<b>Component</b>"]
  h_1["<b>Description</b>"]
  c_0_0["Image name"]
  c_0_1["**Required**. Identifies the image within the documentation catalog. The name must be unique across all images in the..."]
  c_1_0["Appearance"]
  c_1_1["**Optional**. Identifies the appearance mode in which DocC uses the image. Add `~dark` directly after the image name ..."]
  c_2_0["Display scale"]
  c_2_1["**Optional**. Identifies the display scale at which DocC uses the image. Possible values are `@1x`, `@2x`, and `@3x`...."]
  c_3_0["File extension"]
  c_3_1["**Required**. Identifies the type of image. The supported file extensions are `png`, `jpg`, `jpeg`, `svg` and `gif`."]
```

| Component | Description |
|---|---|
| Image name | **Required**. Identifies the image within the documentation catalog. The name must be unique across all images in the catalog, even if you store them in separate folders. |
| Appearance | **Optional**. Identifies the appearance mode in which DocC uses the image. Add `~dark` directly after the image name to identify the image as a dark mode variant. |
| Display scale | **Optional**. Identifies the display scale at which DocC uses the image. Possible values are `@1x`, `@2x`, and `@3x`. When specifying a display scale, add it directly before the file extension. |
| File extension | **Required**. Identifies the type of image. The supported file extensions are `png`, `jpg`, `jpeg`, `svg` and `gif`. |


To best support your readers, provide images in standard resolution and `@2x` scale.
For example, the following are all valid DocC image filenames:
`sloth.png`
`sloth~dark.png`
`sloth~dark@2x.png`
Include the image files in your documentation catalog. For more information, see [Documenting a Swift Framework or Package](https://docs.swift.org/latest/documentation/docc/documenting-a-swift-framework-or-package).
To add an image, use an exclamation mark (`!`), a set of brackets (`[]`), and a set of parentheses (`()`).
Within the brackets, add a description of the image. This text, otherwise known as *alternative text*, is used by screen readers for people who have vision difficulties. Provide enough detail to describe the image so that people can understand what the image shows.
Within the parentheses, include only the image name. Omit the appearance, display scale, and file extension components. Don’t include the path to the image.
```markdown
![A sloth hanging off a tree.](sloth)
```

## Structure and Formatting

- [Formatting Your Documentation Content](https://docs.swift.org/latest/documentation/docc/formatting-your-documentation-content)
- [Adding Tables of Data](https://docs.swift.org/latest/documentation/docc/adding-tables-of-data)
- [Other Formatting Options](https://docs.swift.org/latest/documentation/docc/other-formatting-options)
- [Adding Structure to Your Documentation Pages](https://docs.swift.org/latest/documentation/docc/adding-structure-to-your-documentation-pages)
- [Customizing the Appearance of Your Documentation Pages](https://docs.swift.org/latest/documentation/docc/customizing-the-appearance-of-your-documentation-pages)