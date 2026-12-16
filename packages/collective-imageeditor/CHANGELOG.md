# Changelog

<!-- You should *NOT* be adding new change log entries to this file.
     You should create a file in the news directory instead.
     For helpful instructions, please see:
     https://6.docs.plone.org/contributing/index.html#contributing-change-log-label
-->

<!-- towncrier release notes start -->

## 2.0.0a1 (2026-12-16)


### Feature

- Accepted the `smooth` filter of image layers in the `image_design` field. @Humanaice 
- Added ``alphaMask`` support on image layers (PNG and WebP blob assets) and enabled ``background_removal`` by default when ``rembg`` is installed. @Humanaice 
- Added the Plone backend of plone-image-editor: the `collective.imageeditor.design` behavior, enabled on Image, which stores the layered design of an image in the `image_design` field with its pictures kept once as blobs and served by `@@image-design-asset/<sha256>`; the Image editor control panel; the `@image-editor-settings` service; and the `@remove-background` service, which uses the optional `rembg` extra. @Humanaice 


### Internal

- Moved the package to `packages/collective-imageeditor`, in the repoplone 2.x layout; the `backend` app of the repository installs it from there. The acceptance layer of the Volto and Aurora apps moved to that app, so `collective.imageeditor.testing` keeps only the integration and functional layers. @ericof 


### Documentation

- The development section of the README runs the `make` targets in the `backend` app of the repository, which installs and checks the add-on, instead of in the add-on's own folder, which has no `Makefile`. @ericof 


### Tests

- Tested the add-on on every Plone and Python version it declares: Plone 6.1 with Python 3.11 to 3.13, and Plone 6.2 with Python 3.11 to 3.14. `make lint` now fails on code that needs fixing or formatting instead of changing it, as CI runs it; `make format` changes it. @Humanaice [#37](https://github.com/collective/plone-image-editor/issues/37)
