# Changelog

<!-- You should *NOT* be adding new change log entries to this file.
     You should create a file in the news directory instead.
     For helpful instructions, please see:
     https://6.docs.plone.org/contributing/index.html#contributing-change-log-label
-->

<!-- towncrier release notes start -->

## 2.0.0-alpha.1 (2026-12-16)


### Feature

- Added a smooth filter that softens a picture and keeps its edges, and kept the transparency of a design when the automatic output format would have turned it into a JPEG. @Humanaice 
- Added the host-neutral core of the image editor, shared by the Volto and Aurora add-ons. @Humanaice 


### Bugfix

- Added the `smooth` filter to `schema.json`, which the editor already saves and `collective.imageeditor` already accepts: the two copies of the schema are the same again, and a test keeps them so. @Humanaice 
- Kept the default of a setting that the host gives as `undefined`, such as the fonts of a site that lists none: adding a text failed. @Humanaice 


### Internal

- The test that keeps `schema.json` the same as the backend's copy reads it from `packages/collective-imageeditor`, where the backend add-on moved. @ericof 


### Documentation

- Added Storybook guides, and stories with play functions and accessibility checks for the editor, its color picker and its panels. @Humanaice [#37](https://github.com/collective/plone-image-editor/issues/37)


### Tests

- Tested the editor's accessibility with axe in each of its modes. @Humanaice
