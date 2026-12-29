
# Formatting Your Documentation Content

Enhance your content’s presentation with special formatting and styling for text and lists.
## Overview

Use [Markdown](https://daringfireball.net/projects/markdown/syntax), a lightweight markup language, to give structure and style to your documentation. DocC includes a custom dialect of Markdown, documentation markup, which extends Markdown’s syntax to include features like symbol linking, improved image support, term lists, and asides.
To ensure consistent structure and styling, use DocC’s documentation markup for all of the documentation you write.
### Add a Page Title and Section Headers

To add a page title, precede the text you want to use with a hash (`#`) and a space. For the page title of an article or API collection, use plain text only.
```markdown
# Getting Started with Sloths
```

Page titles must be the first line of content in a documentation file. One or more empty lines can precede the page title.
For the page title of a landing page, enter a symbol link by wrapping the framework’s module name within a set of double backticks (\`\`).
```markdown
# ``SlothCreator``
```

For a documentation extension file, enter a symbol link by wrapping the path to the symbol within double backticks (\`\`). The path may start with the framework’s module name or with the name of a top-level symbol in the module.
The following example shows a documentation extension link starting with a framework module name:
```markdown
# ``SlothCreator/CareSchedule/Event``
```

The following example shows a documentation extension link to the same symbol starting with a top-level symbol name:
```markdown
# ``CareSchedule/Event``
```

Augment every page title with a short and concise single-sentence abstract or summary that provides additional information about the content. Add the summary using a new paragraph directly below the page title.
```markdown
# Getting Started with Sloths

Create a sloth and assign personality traits and abilities.
```

To add a header for an Overview or a Discussion section, use a double hash (`##`) and a space, and then include either term in plain text.
```markdown
## Overview
```

For all other section headers, use a triple hash (`###`) and a space, and then add the title of the header in plain text.
```markdown
### Create a Sloth
```

Use this type of section header in framework landing pages, top-level pages, articles, and occasionally in symbol reference pages where you need to provide more detail.
### Format Text in Bold, Italics, and Code Voice

DocC provides three ways to format the text in your documentation. You can apply bold or italic styling, or you can use code voice, which renders the specified text in a monospace font.
To add bold styling, wrap the text in a pair of double asterisks (`**`). Alternatively, use double underscores (`__`).
The following example uses bold styling for the names of the sloths:
```markdown
**Super Sloth**: Likes to eat sticks.
__Silly Sloth__: Prefers twigs for breakfast.
```

Use italicized text to introduce new or alternative terms to the reader. To add italic styling, wrap the text in a set of single underscores (`_`) or single asterisks (`*`).
The following example uses italics for the words *metabolism* and *habitat*:
```markdown
A sloth's _metabolism_ is highly dependent on its *habitat*.
```

Use code voice to refer to symbols inline, or to include short code fragments, such as class names or method signatures.  To add code voice, wrap the text in a set of backticks (\`).
In the following example, DocC renders the words *ice*, *fire*, *wind*, and *lightning* in a monospace font:
```markdown
If your sloth possesses one of the special powers: `ice`, `fire`,
`wind`, or `lightning`.
```

To include multiple lines of code, use a code listing instead. For more information, see [Add Code Listings](https://docs.swift.org/latest/documentation/docc/formatting-your-documentation-content#Add-Code-Listings).
### Add Code Listings

DocC includes support for code listings, or fenced code blocks, which allow you to go beyond the basic declaration sections you find in symbol reference pages, and to provide more complete code examples for adopters of your framework. You can include code listings in your in-source symbol documentation, in extension files, and in articles and tutorials.
To create a code listing, start a new paragraph and add three backticks (\`\`\`). Then, directly following the backticks, add the name of the programming language in lowercase text. Add one or more lines of code, and then add a new line and terminate the code listing by adding another three backticks:
```markdown
``` swift
struct Sightseeing: Activity {
    func perform(with sloth: inout Sloth) -> Speed {
        sloth.energyLevel -= 10
        return .slow
    }
}
``` 
```

When formatting your code listing, use spaces to indent lines instead of tabs so that DocC preserves the indentation when compiling your documentation.
DocC uses the programming language you specify to apply the correct syntax color formatting. For the example above, DocC generates the following:
```swift
struct Sightseeing: Activity {
    func perform(with sloth: inout Sloth) -> Speed {
        sloth.energyLevel -= 10
        return .slow
    }
}
```

The following table lists the names of the programming languages you can specify to enable syntax highlighting for a particular code listing. Each language may have one or more aliases.
```mermaid
block-beta
columns 2
  h_0["<b>Name</b>"]
  h_1["<b>Aliases</b>"]
  c_0_0["bash"]
  c_0_1["sh, zsh"]
  c_1_0["c"]
  c_1_1["h"]
  c_2_0["cpp"]
  c_2_1["cc, c++, h++, hpp, hh, hxx, cxx"]
  c_3_0["css"]
  c_3_1["-"]
  c_4_0["diff"]
  c_4_1["patch"]
  c_5_0["http"]
  c_5_1["https"]
  c_6_0["java"]
  c_6_1["jsp"]
  c_7_0["javascript"]
  c_7_1["js, jsx, mjs, cjs"]
  c_8_0["json"]
  c_8_1["-"]
  c_9_0["llvm"]
  c_9_1["-"]
  c_10_0["markdown"]
  c_10_1["md, mkdown, mkd"]
  c_11_0["objective-c"]
  c_11_1["mm, objc, obj-c, objectivec"]
  c_12_0["perl"]
  c_12_1["pl, pm"]
  c_13_0["php"]
  c_13_1["-"]
  c_14_0["python"]
  c_14_1["py, gyp, ipython"]
  c_15_0["ruby"]
  c_15_1["rb, gemspec, podspec, thor, irb"]
  c_16_0["scss"]
  c_16_1["-"]
  c_17_0["shell"]
  c_17_1["console, shellsession"]
  c_18_0["swift"]
  c_18_1["-"]
  c_19_0["typescript"]
  c_19_1["ts, tsx, mts, cts"]
  c_20_0["xml"]
  c_20_1["html, xhtml, rss, atom, xjb, xsd, xsl, plist, wsf, svg"]
  c_21_0["yaml"]
  c_21_1["yml"]
```

| Name | Aliases |
|---|---|
| bash | sh, zsh |
| c | h |
| cpp | cc, c++, h++, hpp, hh, hxx, cxx |
| css |  |
| diff | patch |
| http | https |
| java | jsp |
| javascript | js, jsx, mjs, cjs |
| json |  |
| llvm |  |
| markdown | md, mkdown, mkd |
| objective-c | mm, objc, obj-c, objectivec |
| perl | pl, pm |
| php |  |
| python | py, gyp, ipython |
| ruby | rb, gemspec, podspec, thor, irb |
| scss |  |
| shell | console, shellsession |
| swift |  |
| typescript | ts, tsx, mts, cts |
| xml | html, xhtml, rss, atom, xjb, xsd, xsl, plist, wsf, svg |
| yaml | yml |


### Add Bulleted, Numbered, and Term Lists

DocC supports the following list types:
```mermaid
block-beta
columns 2
  h_0["<b>Type</b>"]
  h_1["<b>Usage</b>"]
  c_0_0["Bulleted list"]
  c_0_1["Groups items that can appear in any order."]
  c_1_0["Numbered list"]
  c_1_1["Delineates a sequence of events in a particular order."]
  c_2_0["Term list"]
  c_2_1["Defines a series of term-definition pairs."]
```

| Type | Usage |
|---|---|
| Bulleted list | Groups items that can appear in any order. |
| Numbered list | Delineates a sequence of events in a particular order. |
| Term list | Defines a series of term-definition pairs. |


Don’t add images or code listings between list items. Bulleted and numbered lists must contain two or more items.
To create a bulleted list, precede each of the list’s items with an asterisk (`*`) and a space. Alternatively, use a dash (`-`) or a plus sign (`+`) instead of an asterisk (`*`); the list markers are interchangeable.
```markdown
* Ice
- Fire
* Wind
+ Lightning
```

To create a numbered list, precede each of the list’s items with the number of the step, then a period (`.`) and a space.
```markdown
1. Give the sloth some food.
2. Take the sloth for a walk.
3. Read the sloth a story.
4. Put the sloth to bed.
```

To create a term list, precede each term with a dash (`-`) and a space, the `term` keyword, and another space. Then add a colon (`:`), a space, and the definition after the term.
```markdown
- term Ice: Ice sloths thrive below freezing temperatures.
- term Fire: Fire sloths thrive at boiling temperatures.
- term Wind: Wind sloths thrive at soaring altitudes.
- term Lightning: Lightning sloths thrive in stormy climates.
```

A list item’s text, including terms and their definitions, can use the same style attributes as other text, and include links to other content, including symbols.
## Structure and Formatting

- [Adding Tables of Data](https://docs.swift.org/latest/documentation/docc/adding-tables-of-data)
- [Other Formatting Options](https://docs.swift.org/latest/documentation/docc/other-formatting-options)
- [Adding Images to Your Content](https://docs.swift.org/latest/documentation/docc/adding-images)
- [Adding Structure to Your Documentation Pages](https://docs.swift.org/latest/documentation/docc/adding-structure-to-your-documentation-pages)
- [Customizing the Appearance of Your Documentation Pages](https://docs.swift.org/latest/documentation/docc/customizing-the-appearance-of-your-documentation-pages)