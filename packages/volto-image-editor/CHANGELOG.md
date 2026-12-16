# Changelog

<!-- You should *NOT* be adding new change log entries to this file.
     You should create a file in the news directory instead.
     For helpful instructions, please see:
     https://6.docs.plone.org/contributing/index.html#contributing-change-log-label
-->

<!-- towncrier release notes start -->

## 2.0.0-alpha.1 (2026-12-16)


### Breaking

- Removed the settings of the old cropper from `config.settings.imageEditor` (`aspectRatio`, `imageRestriction`, `stencilType`, `minWidth`, `minHeight`, `maxCropWidth`, `maxCropHeight`, `scalable`, `stencilGrid`, `minScale`, `maxScale`) and the `react-advanced-cropper` dependency. `config.settings.imageEditor` now takes the editor's settings, such as `tools`, `canvasPresets` or `maxCanvasSize`; see the README. @Humanaice 


### Feature

- Added the Plone ColorPicker integration, visible layer reorder arrows and drag-and-drop, magic-wand and brush alpha-mask tools, animated GIF support, expanded Storybook stories, and Sphinx documentation. @Humanaice 
- Kept the layers of an image, to edit them again, on sites with the `collective.imageeditor` backend add-on, which also offers background removal and a control panel. @Humanaice 
- Replaced the crop dialog with a layered image editor: add images from the computer or the site, text and shapes; move, resize, rotate, crop, flip and adjust each layer; undo and redo; and work by keyboard and screen reader. The editor loads only when it is opened. @Humanaice 


### Bugfix

- Named the file widget's drop zone with the text it shows, such as "Replace existing file", so that a voice command with that text reaches it. @Humanaice 


### Internal

- Moved the stories of the editor's panels to the core, whose stories are in the Aurora app's Storybook. @Humanaice [#37](https://github.com/collective/plone-image-editor/issues/37)
- Developed and tested the add-on with Volto 19.8.3, whose Volto app installs one webpack only: `webpack` is pinned to Volto's catalog, as the Storybook build breaks when two copies meet. @Humanaice [#37](https://github.com/collective/plone-image-editor/issues/37)
- Moved the Volto app that develops the add-on to `volto/`, and dropped release-it: repoplone releases the packages. @Humanaice [#37](https://github.com/collective/plone-image-editor/issues/37)
- Kept development paths out of the published package: its `tsconfig.json` maps only the add-on itself, as Volto applies the paths of an installed add-on to the site's build, and the paths into this repository's Volto are in `tsconfig.dev.json`. The package lists its `files`, so it no longer ships its stories, and it has a README again. @Humanaice [#37](https://github.com/collective/plone-image-editor/issues/37)
- Bundled the React of the Volto project with the editor's core, through `razzle.extend.js`: in this repository, the core is shared with the Plone Aurora app, whose React 19 could otherwise reach the editor. @Humanaice [#38](https://github.com/collective/plone-image-editor/issues/38)


### Tests

- Ran the acceptance tests against `collective.imageeditor`, with Volto reaching the backend through its proxy, as in production, and tested that the layers of a saved image come back in the next edit, and that a canvas preset added in the control panel sizes the saved image. @Humanaice [#37](https://github.com/collective/plone-image-editor/issues/37)

## 1.3.0 (2026-11-10)


### Bugfix

- Fixed the image shown smaller than the cropper and off its centre when it was ready before the editor's modal had finished opening. @ericof [#27](https://github.com/collective/volto-image-editor/issues/27)


### Internal

- Corrected the observer to watch the correct element and attached it to onReady. @TimoBroeskamp [#27](https://github.com/collective/volto-image-editor/issues/27)


### Tests

- Moved the acceptance tests from Cypress to Playwright, and added tests for saving, cancelling, adjustments, rotation, aspect ratio, editing a stored image, and the cropper layout when the editor opens. @ericof [#32](https://github.com/collective/volto-image-editor/issues/32)

## 1.2.0 (2026-10-12)


### Internal

- Fixed the image being displaced on first edit. @TimoBroeskamp [#27](https://github.com/collective/volto-image-editor/issues/27)
- Updated the add-on boilerplate to the latest cookieplone-templates frontend add-on template: Volto 19.5.0, pnpm 10, Vitest for unit tests, and updated GitHub workflows. @ericof [#29](https://github.com/collective/volto-image-editor/issues/29)

## 1.1.0 (2026-10-07)

### Internal

- Updated according to the figma-design and improved styles for usage with the distributions @TimoBroeskamp 

## 1.0.1 (2026-03-03)

### Feature

- Added support for lazyload the widget. @sneridagh 

### Internal

- Fixed Acceptance Tests and added them to main.yml. @humanaice [#23](https://github.com/collective/volto-image-editor/issue/23)
- Use Volto 19a27. @sneridagh 

## 1.0.0 (2025-12-08)

### Feature

- CA, ES translations. @sneridagh [#16](https://github.com/collective/volto-image-editor/issue/16)
- DE translations. @sneridagh [#17](https://github.com/collective/volto-image-editor/issue/17)
- Allow overriding the default settings for an ImageEditor per project. @ericof [#18](https://github.com/collective/volto-image-editor/issue/18)

### Internal

- Added portuguese translation & Update translation files. @humanaice [#3](https://github.com/collective/volto-image-editor/issue/3)
- Fixed circle crop. @humanaice [#8](https://github.com/collective/volto-image-editor/issue/8)
- Updated to use plone/components and removed react-icons + add cypress. @humanaice [#12](https://github.com/collective/volto-image-editor/issue/12)
- Registering as custom widget and removing shadow. @humanaice [#14](https://github.com/collective/volto-image-editor/issue/14)
- Changed the CSS to facilitate future modifications, with variables and new icons. @humanaice 
- Updated Slider to make it more simple and intuitive. @humanaice 

## 1.0.0-alpha.2 (2025-10-29)

### Feature

- Update README to include a small demo of @plone-collective/volto-image-editor. @humanaice [#4](https://github.com/collective/volto-image-editor/issue/4)
- Add Storybook stories for all components. @humanaice [#5](https://github.com/collective/volto-image-editor/issue/5)

## 1.0.0-alpha.1 (2025-10-20)

### Feature

- Adds support editing the brightness of an image. @Humanaice 
- Adds support editing the contrast of an image. @Humanaice 
- Adds support editing the hue of an image. @Humanaice 
- Adds support editing the saturation of an image. @Humanaice 
- Adds support for image cropping. @Humanaice 
- Adds support for image flipping. @Humanaice 
- Adds support for rotating the image by 90 degrees clockwise and counter-clockwise. @Humanaice 
- Implement a widget to edit Images in Volto. @Humanaice 

### Internal

- Adds basic instructions to use GitHub Copilot features. @ericof 
- Implement GitHub Action's workflows. @ericof
