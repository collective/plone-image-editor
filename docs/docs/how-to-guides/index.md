---
myst:
  html_meta:
    "description": "How-to guides for Plone Image Editor: install the add-ons, edit images, remove backgrounds, configure the editor, and upgrade."
    "property=og:description": "How-to guides for Plone Image Editor: install the add-ons, edit images, remove backgrounds, configure the editor, and upgrade."
    "property=og:title": "How-to guides"
    "keywords": "Plone, Volto, Plone Aurora, image editor, how-to"
---

# 🛠️ How-to guides

How-to guides take you through the steps to reach one result.

(how-to-guides-install-label)=

## 📦 Install

Install the backend add-on on the Plone site, then the add-on of the frontend your site runs: Volto or Plone Aurora.
A site runs one frontend.
Install only one of the two frontend add-ons.

````{grid} 1 1 3 3
:gutter: 3

```{grid-item-card} 🐍 Install the backend add-on
:link: install-backend
:link-type: doc

Add `collective.imageeditor` to a Plone project, to keep the layers and remove backgrounds.
```

```{grid-item-card} 🌋 Install the add-on in a Volto project
:link: install-volto
:link-type: doc

Add `@plone-collective/volto-image-editor` to a site with Volto.
```

```{grid-item-card} 🌅 Install the add-on in a Plone Aurora project
:link: install-aurora
:link-type: doc

Add `@plone-collective/aurora-image-editor` to a site with Plone Aurora.
```
````

(how-to-guides-edit-label)=

## ✏️ Edit images

````{grid} 1 1 2 2
:gutter: 3

```{grid-item-card} 🧱 Edit images, layers, and GIFs
:link: edit-images-and-layers
:link-type: doc

Add and arrange layers, style text, crop and adjust pictures, and edit animated GIFs.
```

```{grid-item-card} 🪄 Remove and refine backgrounds
:link: remove-and-refine-backgrounds
:link-type: doc

Remove the background of a picture on the server, and refine it with the magic wand and the brush.
```
````

(how-to-guides-configure-label)=

## ⚙️ Configure

````{grid} 1 1 2 2
:gutter: 3

```{grid-item-card} 🎛️ Configure the editor of a site
:link: configure-the-editor
:link-type: doc

Set the canvas sizes, fonts, export format, and background removal in the control panel.
```

```{grid-item-card} 🎨 Customize and theme the editor
:link: customize-and-theme
:link-type: doc

Set the defaults of the editor in code, restyle it, and give it your own color picker.
```
````

(how-to-guides-upgrade-label)=

## ⬆️ Upgrade

````{grid} 1 1 2 2
:gutter: 3

```{grid-item-card} ⬆️ Upgrade from 1.x to 2.0
:link: upgrade-to-2
:link-type: doc

Move a Volto site from the cropper of `@plone-collective/volto-image-editor` 1.x to the layered editor.
```
````

```{toctree}
:maxdepth: 1
:hidden: true

install-backend
install-volto
install-aurora
edit-images-and-layers
remove-and-refine-backgrounds
configure-the-editor
customize-and-theme
upgrade-to-2
```
