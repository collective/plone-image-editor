---
myst:
  html_meta:
    "description": "Plone Image Editor adds a layered, accessible image editor to the image fields of Plone sites with Volto or Plone Aurora."
    "property=og:description": "Plone Image Editor adds a layered, accessible image editor to the image fields of Plone sites with Volto or Plone Aurora."
    "property=og:title": "Plone Image Editor"
    "keywords": "Plone, Volto, Plone Aurora, image editor, collective.imageeditor"
---

# 🖼️ Plone Image Editor

Plone Image Editor adds a layered image editor to the image fields of Plone sites.
Editors select {guilabel}`Edit image` next to an image field, and the editor opens over the page.

```{image} /_static/screenshots/volto-editor.png
:alt: The image editor in Volto, with a photo, a star, and a headline as three layers, and the properties of the headline in the side panel.
```

With the editor, you can:

-   🧱 Combine pictures, text, and shapes as layers on a canvas, and reorder, hide, or lock them.
-   ✂️ Crop, rotate, and adjust the brightness, contrast, saturation, hue, and blur of a picture.
-   🪄 Remove the background of a picture automatically, or erase and restore it with a magic wand and a brush.
-   🎞️ Edit animated GIFs, and keep their animation.
-   💾 Save the flattened image, and keep its layers to edit them again later.

The editor works with the keyboard and with screen readers.

(index-frontend-label)=

## 🧭 Choose your frontend

A Plone site runs one frontend: Volto or Plone Aurora.
Plone Image Editor has an add-on for each.
Install only the add-on of the frontend your site runs.

````{grid} 1 1 2 2
:gutter: 3

```{grid-item-card} 🌋 Volto
:link: how-to-guides/install-volto
:link-type: doc
:img-top: /_static/screenshots/volto-image-field.png
:img-alt: The edit form of an Image in Volto, with the Edit image button below the image.

Install `@plone-collective/volto-image-editor`, for sites on Volto 18 or 19.
```

```{grid-item-card} 🌅 Plone Aurora
:link: how-to-guides/install-aurora
:link-type: doc
:img-top: /_static/screenshots/aurora-image-field.png
:img-alt: The edit form of an Image in Plone Aurora, with the Edit image button below the image.

Install `@plone-collective/aurora-image-editor`, for sites on Plone Aurora 1.0, in alpha.
```
````

Both add-ons work alone.
The editor then saves the flattened image only.
The backend add-on, `collective.imageeditor`, keeps the layers of an image and removes backgrounds on the server.
It also adds a control panel for the editor.
{doc}`how-to-guides/install-backend` shows how.

(index-packages-label)=

## 📦 Packages

The project publishes four packages, released together with the same version.

| Package | What it is | License |
| --- | --- | --- |
| `@plone-collective/volto-image-editor` | The add-on for sites with Volto | MIT |
| `@plone-collective/aurora-image-editor` | The add-on for sites with Plone Aurora | MIT |
| `collective.imageeditor` | The backend add-on: keeps the layers, removes backgrounds, and has the control panel | GPL version 2 |
| `@plone-collective/image-editor-core` | The editor itself, shared by both frontend add-ons | MIT |

The core comes with either frontend add-on.
You do not install it yourself.

(index-docs-label)=

## 📚 Documentation

````{grid} 1 1 2 2
:gutter: 3

```{grid-item-card} 🎓 Tutorials
:link: tutorials/index
:link-type: doc

Run the demo of this repository and make your first layered image.
```

```{grid-item-card} 🛠️ How-to guides
:link: how-to-guides/index
:link-type: doc

Install the add-ons, edit images, remove backgrounds, configure the editor, and upgrade from 1.x.
```

```{grid-item-card} 📖 Reference
:link: reference/index
:link-type: doc

The settings, the REST API, the design JSON schema, and the API of the core.
```

```{grid-item-card} 💡 Concepts
:link: concepts/index
:link-type: doc

How the packages fit together, and how a design keeps its layers.
```
````

To work on this project, read {doc}`contributing/index`.

```{toctree}
:maxdepth: 2
:hidden: true

tutorials/index
how-to-guides/index
reference/index
concepts/index
```

```{toctree}
:caption: Appendices
:maxdepth: 1
:hidden: true

contributing/index
glossary
```
