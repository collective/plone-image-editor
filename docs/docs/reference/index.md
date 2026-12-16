---
myst:
  html_meta:
    "description": "Reference of Plone Image Editor: settings, REST API, design JSON schema, and the API of the core package."
    "property=og:description": "Reference of Plone Image Editor: settings, REST API, design JSON schema, and the API of the core package."
    "property=og:title": "Reference"
    "keywords": "Plone, image editor, settings, REST API, JSON schema"
---

# 📖 Reference

The reference describes the settings, the services, and the formats of Plone Image Editor.

````{grid} 1 1 2 2
:gutter: 3

```{grid-item-card} ⚙️ Configuration
:link: configuration
:link-type: doc

The settings of the frontend add-ons, and the registry records of `collective.imageeditor`.
```

```{grid-item-card} 🔌 REST API
:link: rest-api
:link-type: doc

`@image-editor-settings`, `@remove-background`, and the view that serves the pictures of a design.
```

```{grid-item-card} 🧾 Design JSON schema
:link: design-schema
:link-type: doc

The document that the `image_design` field stores: the canvas and its layers.
```

```{grid-item-card} ⚛️ Core package API
:link: core-api
:link-type: doc

The props of `<ImageEditor />`, and the helpers of `@plone-collective/image-editor-core`.
```
````

```{toctree}
:maxdepth: 1
:hidden: true

configuration
rest-api
design-schema
core-api
```
