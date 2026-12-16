# Changelog

<!-- You should *NOT* be adding new change log entries to this file.
     You should create a file in the news directory instead.
     For helpful instructions, please see:
     https://6.docs.plone.org/contributing/index.html#contributing-change-log-label
-->

<!-- towncrier release notes start -->

## 2.0.0-alpha.1 (2026-12-16)


### Feature

- The editor follows Quanta, the design system of the CMS UI: its colors, and a color picker made of Quanta's button, popover and swatches. @Humanaice [#38](https://github.com/collective/plone-image-editor/issues/38)
- Added the image editor to the image fields of Plone Aurora, with the layers kept for the next edit and background removal on sites with the `collective.imageeditor` backend add-on. @Humanaice 


### Bugfix

- Fixed the untranslated texts of the add-on in a production build: it uses the react-i18next of Plone Aurora, from its catalog, instead of a newer copy of its own. @Humanaice [#38](https://github.com/collective/plone-image-editor/issues/38)


### Internal

- Added Storybook stories with play functions and accessibility checks for the editor in Plone Aurora, Quanta's color picker and the image widgets. @Humanaice [#37](https://github.com/collective/plone-image-editor/issues/37)
- Developed and tested the add-on with Plone Aurora 1.0.0-alpha.38. @Humanaice [#38](https://github.com/collective/plone-image-editor/issues/38)
- Developed the add-on in the Plone Aurora app of this repository instead of an Aurora checkout, closed the ranges of its Plone peer dependencies below the next major version, and replaced the `any` types. @Humanaice [#38](https://github.com/collective/plone-image-editor/issues/38)
- Added the `aurora-addon` keyword to the package.json of the add-on in Plone Aurora, so its listing shows the add-on as an Aurora add-on. @ericof 


### Documentation

- The README links to `collective.imageeditor` in its new folder, `packages/collective-imageeditor`. @ericof 


### Tests

- Ran the acceptance tests against `collective.imageeditor`, and tested that the layers of a saved image come back in the next edit, and that a canvas preset added in the control panel sizes the saved image. An Image has no blocks, so its edit form shows the image field without a Metadata tab: the tests and the README say so. @Humanaice [#37](https://github.com/collective/plone-image-editor/issues/37)
- Tested the accessibility of the image field and its layers with axe. @Humanaice [#38](https://github.com/collective/plone-image-editor/issues/38)
