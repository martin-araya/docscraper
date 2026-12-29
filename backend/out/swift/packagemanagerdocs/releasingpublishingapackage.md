
# Releasing and publishing a Swift package

Share a specific version of your package.
## Overview

Swift Package Manager expects a package to be remotely shared as a single Git repository, with a tag that conforms to a full semantic version, and a `Package.swift` manifest in the root of the repository.
To publish a package that is hosted in a Git repository, create and push a semantic version tag. Swift package manager expects the tag to be a full semantic version, that includes major, minor, and patch versions in the tag.
The following commands illustrate adding a tag `1.0.0` and pushing those tags to the remote repository:
```bash
$ git tag 1.0.0
$ git push origin --tags
```

A tag in the form of `1.0` isn’t recognized by Swift Package Manager as a complete semantic version. Include all three integers reflecting the major, minor, and patch version information.
With the tag in place, other packages can depend on the package you tagged through your source repository. An example of a published package can be found at [github.com/apple/example-package-playingcard](https://github.com/apple/example-package-playingcard/) with multiple releases available.
To read more about adding a dependency to your package, read [Adding dependencies to a Swift package](https://docs.swift.org/latest/documentation/packagemanagerdocs/addingdependencies).
## Building Packages

- [Creating a Swift package](https://docs.swift.org/latest/documentation/packagemanagerdocs/creatingswiftpackage)
- [Setting the Swift tools version](https://docs.swift.org/latest/documentation/packagemanagerdocs/settingswifttoolsversion)
- [Using build configurations](https://docs.swift.org/latest/documentation/packagemanagerdocs/usingbuildconfigurations)
- [Packaging based on the version of Swift](https://docs.swift.org/latest/documentation/packagemanagerdocs/swiftversionspecificpackaging)
- [Bundling resources with a Swift package](https://docs.swift.org/latest/documentation/packagemanagerdocs/bundlingresources)
- [Generating Software Bill of Materials (SBOM)](https://docs.swift.org/latest/documentation/packagemanagerdocs/generatingsboms)
- [Continuous Integration Workflows](https://docs.swift.org/latest/documentation/packagemanagerdocs/continuousintegration)
- [Using shell completion scripts](https://docs.swift.org/latest/documentation/packagemanagerdocs/usingshellcompletion)