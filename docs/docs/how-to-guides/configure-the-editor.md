---
myst:
  html_meta:
    "description": "Set the canvas sizes, fonts, export format, and background removal of the image editor in the control panel of a Plone site."
    "property=og:description": "Set the canvas sizes, fonts, export format, and background removal of the image editor in the control panel of a Plone site."
    "property=og:title": "Configure the editor of a site"
    "keywords": "Plone, image editor, control panel, settings"
---

# 🎛️ Configure the editor of a site

This guide shows you how to set the image editor up for a whole site, in the {guilabel}`Image editor` control panel.
The control panel comes with `collective.imageeditor`.
{doc}`install-backend` shows how to install it.

(configure-the-editor-open-label)=

## 🧭 Open the control panel

Log in as a Manager or a Site Administrator, and open the control panel of your frontend.

`````{tab-set}
:sync-group: frontend

````{tab-item} Volto
:sync: volto

Open {menuselection}`Site Setup --> Image editor`, at `/controlpanel/image-editor`.

```{image} /_static/screenshots/volto-control-panel.png
:alt: The Image editor control panel in Volto, with the Background removal, Maximum canvas size, Export format, Export quality, and Canvas presets settings.
```
````

````{tab-item} Plone Aurora
:sync: aurora

Open {menuselection}`Site setup --> Image editor`, at `/@@controlpanel/image-editor`.

```{image} /_static/screenshots/aurora-control-panel.png
:alt: The Image editor control panel in Plone Aurora, with the Background removal, Maximum canvas size, Export format, Export quality, and Canvas presets settings.
```
````
`````

(configure-the-editor-set-label)=

## ⚙️ Change the settings

1.  Change the settings you need.
1.  Save the control panel.

The editor reads the settings each time it opens.
Editors see the change the next time they select {guilabel}`Edit image`.

| Setting | What it changes |
| --- | --- |
| {guilabel}`Background removal` | Shows the {guilabel}`Remove background` button, when the server has the `rembg` extra. |
| {guilabel}`Maximum canvas size` | The longest side, in pixels, of a canvas or of an imported image. Larger images are scaled down. |
| {guilabel}`Export format` | The format of the saved image. {guilabel}`Same as the source` keeps the format of the edited image, or uses PNG when it cannot. |
| {guilabel}`Export quality` | The quality of JPEG and WebP exports, from 1 to 100. |
| {guilabel}`Canvas presets` | The sizes offered for a new canvas, one per line, as `Label\|width\|height`. |
| {guilabel}`Fonts` | The fonts offered for text layers, one CSS `font-family` value per line. The fonts must be available in the browser. |
| {guilabel}`Maximum image size (MB)` | The largest picture accepted in a design or by background removal. |

{ref}`configuration-backend-label` lists the records, their types, and their defaults.

(configure-the-editor-code-label)=

## 📄 Keep the settings in code

A control panel changes one site.
To ship the same settings to every environment, set them in the profile of your project.
{doc}`install-backend` shows the registry file.

The settings of the control panel take precedence over the defaults that a frontend add-on sets in `config.settings.imageEditor`.
{doc}`customize-and-theme` shows those defaults.
