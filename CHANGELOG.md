# Changelog

<!-- You should *NOT* be adding new change log entries to this file.
     You should create a file in the news directory instead.
     For helpful instructions, please see:
     https://6.docs.plone.org/contributing/index.html#contributing-change-log-label
-->

<!-- towncrier release notes start -->
## 2.0.0a1 (2026-12-16)

### collective.imageeditor


#### Feature

- Accepted the `smooth` filter of image layers in the `image_design` field. @Humanaice 
- Added ``alphaMask`` support on image layers (PNG and WebP blob assets) and enabled ``background_removal`` by default when ``rembg`` is installed. @Humanaice 
- Added the Plone backend of plone-image-editor: the `collective.imageeditor.design` behavior, enabled on Image, which stores the layered design of an image in the `image_design` field with its pictures kept once as blobs and served by `@@image-design-asset/<sha256>`; the Image editor control panel; the `@image-editor-settings` service; and the `@remove-background` service, which uses the optional `rembg` extra. @Humanaice 


#### Internal

- Moved the package to `packages/collective-imageeditor`, in the repoplone 2.x layout; the `backend` app of the repository installs it from there. The acceptance layer of the Volto and Aurora apps moved to that app, so `collective.imageeditor.testing` keeps only the integration and functional layers. @ericof 


#### Documentation

- The development section of the README runs the `make` targets in the `backend` app of the repository, which installs and checks the add-on, instead of in the add-on's own folder, which has no `Makefile`. @ericof 


#### Tests

- Tested the add-on on every Plone and Python version it declares: Plone 6.1 with Python 3.11 to 3.13, and Plone 6.2 with Python 3.11 to 3.14. `make lint` now fails on code that needs fixing or formatting instead of changing it, as CI runs it; `make format` changes it. @Humanaice [#37](https://github.com/collective/plone-image-editor/issues/37)

### @plone-collective/volto-image-editor


#### Breaking

- Removed the settings of the old cropper from `config.settings.imageEditor` (`aspectRatio`, `imageRestriction`, `stencilType`, `minWidth`, `minHeight`, `maxCropWidth`, `maxCropHeight`, `scalable`, `stencilGrid`, `minScale`, `maxScale`) and the `react-advanced-cropper` dependency. `config.settings.imageEditor` now takes the editor's settings, such as `tools`, `canvasPresets` or `maxCanvasSize`; see the README. @Humanaice 


#### Feature

- Added the Plone ColorPicker integration, visible layer reorder arrows and drag-and-drop, magic-wand and brush alpha-mask tools, animated GIF support, expanded Storybook stories, and Sphinx documentation. @Humanaice 
- Kept the layers of an image, to edit them again, on sites with the `collective.imageeditor` backend add-on, which also offers background removal and a control panel. @Humanaice 
- Replaced the crop dialog with a layered image editor: add images from the computer or the site, text and shapes; move, resize, rotate, crop, flip and adjust each layer; undo and redo; and work by keyboard and screen reader. The editor loads only when it is opened. @Humanaice 


#### Bugfix

- Named the file widget's drop zone with the text it shows, such as "Replace existing file", so that a voice command with that text reaches it. @Humanaice 


#### Internal

- Moved the stories of the editor's panels to the core, whose stories are in the Aurora app's Storybook. @Humanaice [#37](https://github.com/collective/plone-image-editor/issues/37)
- Developed and tested the add-on with Volto 19.8.3, whose Volto app installs one webpack only: `webpack` is pinned to Volto's catalog, as the Storybook build breaks when two copies meet. @Humanaice [#37](https://github.com/collective/plone-image-editor/issues/37)
- Moved the Volto app that develops the add-on to `volto/`, and dropped release-it: repoplone releases the packages. @Humanaice [#37](https://github.com/collective/plone-image-editor/issues/37)
- Kept development paths out of the published package: its `tsconfig.json` maps only the add-on itself, as Volto applies the paths of an installed add-on to the site's build, and the paths into this repository's Volto are in `tsconfig.dev.json`. The package lists its `files`, so it no longer ships its stories, and it has a README again. @Humanaice [#37](https://github.com/collective/plone-image-editor/issues/37)
- Bundled the React of the Volto project with the editor's core, through `razzle.extend.js`: in this repository, the core is shared with the Plone Aurora app, whose React 19 could otherwise reach the editor. @Humanaice [#38](https://github.com/collective/plone-image-editor/issues/38)


#### Tests

- Ran the acceptance tests against `collective.imageeditor`, with Volto reaching the backend through its proxy, as in production, and tested that the layers of a saved image come back in the next edit, and that a canvas preset added in the control panel sizes the saved image. @Humanaice [#37](https://github.com/collective/plone-image-editor/issues/37)

### @plone-collective/aurora-image-editor


#### Feature

- The editor follows Quanta, the design system of the CMS UI: its colors, and a color picker made of Quanta's button, popover and swatches. @Humanaice [#38](https://github.com/collective/plone-image-editor/issues/38)
- Added the image editor to the image fields of Plone Aurora, with the layers kept for the next edit and background removal on sites with the `collective.imageeditor` backend add-on. @Humanaice 


#### Bugfix

- Fixed the untranslated texts of the add-on in a production build: it uses the react-i18next of Plone Aurora, from its catalog, instead of a newer copy of its own. @Humanaice [#38](https://github.com/collective/plone-image-editor/issues/38)


#### Internal

- Added Storybook stories with play functions and accessibility checks for the editor in Plone Aurora, Quanta's color picker and the image widgets. @Humanaice [#37](https://github.com/collective/plone-image-editor/issues/37)
- Developed and tested the add-on with Plone Aurora 1.0.0-alpha.38. @Humanaice [#38](https://github.com/collective/plone-image-editor/issues/38)
- Developed the add-on in the Plone Aurora app of this repository instead of an Aurora checkout, closed the ranges of its Plone peer dependencies below the next major version, and replaced the `any` types. @Humanaice [#38](https://github.com/collective/plone-image-editor/issues/38)
- Added the `aurora-addon` keyword to the package.json of the add-on in Plone Aurora, so its listing shows the add-on as an Aurora add-on. @ericof 


#### Documentation

- The README links to `collective.imageeditor` in its new folder, `packages/collective-imageeditor`. @ericof 


#### Tests

- Ran the acceptance tests against `collective.imageeditor`, and tested that the layers of a saved image come back in the next edit, and that a canvas preset added in the control panel sizes the saved image. An Image has no blocks, so its edit form shows the image field without a Metadata tab: the tests and the README say so. @Humanaice [#37](https://github.com/collective/plone-image-editor/issues/37)
- Tested the accessibility of the image field and its layers with axe. @Humanaice [#38](https://github.com/collective/plone-image-editor/issues/38)

### @plone-collective/image-editor-core


#### Feature

- Added a smooth filter that softens a picture and keeps its edges, and kept the transparency of a design when the automatic output format would have turned it into a JPEG. @Humanaice 
- Added the host-neutral core of the image editor, shared by the Volto and Aurora add-ons. @Humanaice 


#### Bugfix

- Added the `smooth` filter to `schema.json`, which the editor already saves and `collective.imageeditor` already accepts: the two copies of the schema are the same again, and a test keeps them so. @Humanaice 
- Kept the default of a setting that the host gives as `undefined`, such as the fonts of a site that lists none: adding a text failed. @Humanaice 


#### Internal

- The test that keeps `schema.json` the same as the backend's copy reads it from `packages/collective-imageeditor`, where the backend add-on moved. @ericof 


#### Documentation

- Added Storybook guides, and stories with play functions and accessibility checks for the editor, its color picker and its panels. @Humanaice [#37](https://github.com/collective/plone-image-editor/issues/37)


#### Tests

- Tested the editor's accessibility with axe in each of its modes. @Humanaice

### Project


#### Feature

- Added container images of the backend, `ghcr.io/collective/plone-image-editor-backend` and an acceptance image, built and published by CI as the frontends' are, and a local stack in `docker-compose.yml` with the backend and both frontends: `make stack-start` and `make stack-create-site`. @Humanaice [#37](https://github.com/collective/plone-image-editor/issues/37)
- Added the Plone Aurora app that develops the Aurora add-on, in `aurora/`, with its own CI: code analysis, translations, unit and acceptance tests, and the container image. @Humanaice [#38](https://github.com/collective/plone-image-editor/issues/38)


#### Bugfix

- The Aurora container image starts: `remark-gfm`, which the server bundle imports, is now a dependency of the Aurora app instead of a development dependency, so the production install keeps it. @Humanaice [#38](https://github.com/collective/plone-image-editor/issues/38)
- The backend container image installs the add-on without its test extras, and the acceptance image without the docs extra: the `sed` that removes them from `mx.ini` matched nothing. @ericof 


#### Internal

- Renamed the project to plone-image-editor: the repository and issue links, the container images (`ghcr.io/collective/plone-image-editor-*`), and the `$id` of the design's JSON schema. The npm package of the Volto add-on keeps its name, `@plone-collective/volto-image-editor`. @Humanaice [#36](https://github.com/collective/plone-image-editor/issues/36)
- Made the Aurora app's Storybook the repository's Storybook, showing the Volto app's Storybook as a reference, and built and tested both in CI. @Humanaice [#37](https://github.com/collective/plone-image-editor/issues/37)
- Added the acceptance server of the Volto and Aurora apps: `make acceptance-backend-start` serves the acceptance layer of the demo project, `demo.testing.ACCEPTANCE_TESTING` (a Volto site with `collective.imageeditor` installed), on port 55001. @Humanaice [#37](https://github.com/collective/plone-image-editor/issues/37)
- Gave the four packages one version, released together, and published them from the release workflow with trusted publishing, as sc-videos does. @Humanaice [#37](https://github.com/collective/plone-image-editor/issues/37)
- Reorganized the repository as a repoplone 2 monorepo: the Volto app that develops the add-on is in `volto/`, and `repository.toml` drives the Makefile and the CI. @Humanaice [#37](https://github.com/collective/plone-image-editor/issues/37)
- Converted the backend to the repoplone 2.x layout: `backend/` is now the demo project, `demo`, which installs `collective.imageeditor` from `packages/collective-imageeditor`, runs its tests with its own and builds the container images. The virtual environment is `.venv`, at the root of the repository, and the VS Code settings follow the new layout. @ericof 
- The documentation builds with the virtual environment of the backend app, `.venv` at the root of the repository: its dependencies are the `docs` extra of `backend/pyproject.toml`, and `docs/pyproject.toml` is gone. The documentation shows the version of `collective.imageeditor` instead of the version of its Sphinx theme, and CI builds it when the backend app or a package changes. @ericof 
- Updated `repository.toml` to repoplone 2.0.0a4: the components became apps, the add-ons got their listing metadata (description, keywords and a screenshot), and the release workflow reads the file with repoplone 2.0.0a4. @ericof 


#### Documentation

- Moved the documentation to `plone-image-editor.readthedocs.io`, and the Storybook to `collective.github.io/plone-image-editor`. @Humanaice [#36](https://github.com/collective/plone-image-editor/issues/36)
- Added a contributing guide, a guide to install the add-on in Plone Aurora, and a guide to upgrade from 1.x to 2.0. CI now builds the documentation with warnings as errors, checks its links, and runs Vale. @Humanaice [#37](https://github.com/collective/plone-image-editor/issues/37)
- Added `AGENTS.md`, the guidance for coding agents, with `CLAUDE.md` as a link to it; it replaces the GitHub Copilot instructions in `.github/instructions`. `make help` lists the targets whose names have digits, such as `make i18n`. @ericof 
- Rewrote the documentation: the home page lets you choose your frontend, Volto or Plone Aurora, with a card for each, and the section indexes are cards. The installation is one guide for the backend add-on and one for each frontend, and a new guide covers the control panel. The pages show screenshots of both frontends, which `make docs-screenshots` captures with `docs/scripts/capture_screenshots.py`, and the documentation uses the Plone logo and favicon. The old addresses of the installation guides and the tutorial redirect to the new pages. @ericof 
- The root `CHANGELOG.md` has, for each release, a section per package, named after it, and a `Project` section; its releases before 2.0, those of `@plone-collective/volto-image-editor` alone, moved under that package's section. The change logs of the packages share the same header, and the README and the contributing guide state the version format and the repoplone version of the release workflow. @ericof

## 1.3.0 (2026-11-10)

### @plone-collective/volto-image-editor

#### Bugfix

- Fixed the image shown smaller than the cropper and off its centre when it was ready before the editor's modal had finished opening. @ericof [#27](https://github.com/collective/volto-image-editor/issues/27)


#### Internal

- Corrected the observer to watch the correct element and attached it to onReady. @TimoBroeskamp [#27](https://github.com/collective/volto-image-editor/issues/27)


#### Tests

- Moved the acceptance tests from Cypress to Playwright, and added tests for saving, cancelling, adjustments, rotation, aspect ratio, editing a stored image, and the cropper layout when the editor opens. @ericof [#32](https://github.com/collective/volto-image-editor/issues/32)

## 1.2.0 (2026-10-12)

### @plone-collective/volto-image-editor

#### Internal

- Fixed the image being displaced on first edit. @TimoBroeskamp [#27](https://github.com/collective/volto-image-editor/issues/27)
- Updated the add-on boilerplate to the latest cookieplone-templates frontend add-on template: Volto 19.5.0, pnpm 10, Vitest for unit tests, and updated GitHub workflows. @ericof [#29](https://github.com/collective/volto-image-editor/issues/29)

## 1.1.0 (2026-10-07)

### @plone-collective/volto-image-editor

#### Internal

- Updated according to the figma-design and improved styles for usage with the distributions @TimoBroeskamp 

## 1.0.1 (2026-03-03)

### @plone-collective/volto-image-editor

#### Feature

- Added support for lazyload the widget. @sneridagh 

#### Internal

- Fixed Acceptance Tests and added them to main.yml. @humanaice [#23](https://github.com/collective/volto-image-editor/issue/23)
- Use Volto 19a27. @sneridagh 

## 1.0.0 (2025-12-08)

### @plone-collective/volto-image-editor

#### Feature

- CA, ES translations. @sneridagh [#16](https://github.com/collective/volto-image-editor/issue/16)
- DE translations. @sneridagh [#17](https://github.com/collective/volto-image-editor/issue/17)
- Allow overriding the default settings for an ImageEditor per project. @ericof [#18](https://github.com/collective/volto-image-editor/issue/18)

#### Internal

- Added portuguese translation & Update translation files. @humanaice [#3](https://github.com/collective/volto-image-editor/issue/3)
- Fixed circle crop. @humanaice [#8](https://github.com/collective/volto-image-editor/issue/8)
- Updated to use plone/components and removed react-icons + add cypress. @humanaice [#12](https://github.com/collective/volto-image-editor/issue/12)
- Registering as custom widget and removing shadow. @humanaice [#14](https://github.com/collective/volto-image-editor/issue/14)
- Changed the CSS to facilitate future modifications, with variables and new icons. @humanaice 
- Updated Slider to make it more simple and intuitive. @humanaice 

## 1.0.0-alpha.2 (2025-10-29)

### @plone-collective/volto-image-editor

#### Feature

- Update README to include a small demo of @plone-collective/volto-image-editor. @humanaice [#4](https://github.com/collective/volto-image-editor/issue/4)
- Add Storybook stories for all components. @humanaice [#5](https://github.com/collective/volto-image-editor/issue/5)

## 1.0.0-alpha.1 (2025-10-20)

### @plone-collective/volto-image-editor

#### Feature

- Adds support editing the brightness of an image. @Humanaice 
- Adds support editing the contrast of an image. @Humanaice 
- Adds support editing the hue of an image. @Humanaice 
- Adds support editing the saturation of an image. @Humanaice 
- Adds support for image cropping. @Humanaice 
- Adds support for image flipping. @Humanaice 
- Adds support for rotating the image by 90 degrees clockwise and counter-clockwise. @Humanaice 
- Implement a widget to edit Images in Volto. @Humanaice 

#### Internal

- Adds basic instructions to use GitHub Copilot features. @ericof 
- Implement GitHub Action's workflows. @ericof
