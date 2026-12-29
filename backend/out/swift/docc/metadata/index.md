
# Metadata

Use metadata directives to instruct DocC how to build certain documentation files.
```swift
@Metadata {
    ...
}
```

## Overview

Use the `Metadata` directive with other directives to configure how certain documentation files build. Place the directive after the documentation page’s title.
Use it with the [DocumentationExtension](https://docs.swift.org/latest/documentation/docc/documentationextension) directive to replace in-source documentation with the documentation extension file’s content.
```markdown
# ``SlothCreator/Sloth``

@Metadata {
    @DocumentationExtension(mergeBehavior: override)
}
```

Use the `Metadata` directive with the [TechnologyRoot](https://docs.swift.org/latest/documentation/docc/technologyroot) directive to customize which article is the top-level page for a documentation catalog (’.docc’ directory) without any framework documentation or other top-level pages.
Use the `Metadata` directive with the [DisplayName](https://docs.swift.org/latest/documentation/docc/displayname) directive to configure a symbol’s documentation page to use a custom display name.
```markdown
# ``SlothCreator``

@Metadata {
    @DisplayName("Sloth Creator")
}
```

Use the `Metadata` directive with the [TitleHeading](https://docs.swift.org/latest/documentation/docc/titleheading) directive to configure the text of a page’s title heading.
```markdown
# ``SlothCreator``

@Metadata {
    @TitleHeading("Release Notes")
}
```

Starting with version 6.0, use the `Metadata` directive with one or more [Redirected](https://docs.swift.org/latest/documentation/docc/redirected) directives to add additional URLs for a page.
```markdown
# ``SlothCreator``

@Metadata {
    @Redirected(from: "old/path/to/page")
    @Redirected(from: "another/old/path/to/page")
}
```

Starting with version 6.0, @Redirected is supported as a child directive of @Metadata. In previous versions, @Redirected must be used as a top level directive.
### Usage in documentation comments

You can specify `@Metadata` configuration in documentation comments to specify [Available](https://docs.swift.org/latest/documentation/docc/available) directives. Other metadata directives are not supported in documentation comments.
Don’t specify an `@Metadata` directive in both the symbol’s documentation comment and its documentation extension file. If you have one in each, DocC will pick the one in the documentation extension and discard the one in the documentation comment.
Before Swift-DocC 6.1, `@Metadata` was not supported in documentation comments.
## Configuring Documentation Behavior

- [Options](https://docs.swift.org/latest/documentation/docc/options)
- [TechnologyRoot](https://docs.swift.org/latest/documentation/docc/technologyroot)
- [Redirected](https://docs.swift.org/latest/documentation/docc/redirected)