
# TechnologyRoot

Configures an article to become a top-level page.
```swift
@TechnologyRoot
```

## Overview

If your documentation only consists of articles, without any framework documentation or other top-level pages, DocC will use the only article or the article with the same base name as the documentation catalog (’.docc’ directory) as the top-level page. If the documentation doesn’t contain an article with the same base name as the documentation catalog, DocC will synthesize a minimal top-level page.
To customize which article is the top-level page of your documentation, add a `TechnologyRoot` directive within a `Metadata` directive in that article:
```md
# Page Title

@Metadata {
   @TechnologyRoot
}
```

 Before Swift-DocC 6.0, article-only documentation catalogs require one of the articles to be marked as a `TechnologyRoot`.
### Containing Elements

The following items can include a technology root element:
- [Metadata](https://docs.swift.org/latest/documentation/docc/metadata)

## Related Documentation

- [Formatting Your Documentation Content](https://docs.swift.org/latest/documentation/docc/formatting-your-documentation-content)

## Configuring Documentation Behavior

- [Options](https://docs.swift.org/latest/documentation/docc/options)
- [Metadata](https://docs.swift.org/latest/documentation/docc/metadata)
- [Redirected](https://docs.swift.org/latest/documentation/docc/redirected)