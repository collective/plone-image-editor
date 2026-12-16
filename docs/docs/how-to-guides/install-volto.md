---
myst:
  html_meta:
    "description": "Add the image editor to the image fields of a Plone site with Volto."
    "property=og:description": "Add the image editor to the image fields of a Plone site with Volto."
    "property=og:title": "Install the add-on in a Volto project"
    "keywords": "Plone, Volto, image editor, install"
---

# 🌋 Install the add-on in a Volto project

This guide shows you how to add the image editor to the image fields of a Plone site with {term}`Volto`.
The add-on works with Volto 18 and 19, and is developed and tested with Volto 19.

A site runs either Volto or Plone Aurora.
If your site runs Plone Aurora, follow {doc}`install-aurora` instead.

(install-volto-dependency-label)=

## 📦 Add the dependency

Your Volto project has an add-on of its own, often called the policy package, in its `packages/` folder.
Add `@plone-collective/volto-image-editor` to the dependencies of your project's add-on, `my-project` in this guide.
Run the command from the folder of your Volto app.

```shell
pnpm --filter my-project add @plone-collective/volto-image-editor
```

List the package in the `addons` key of the `package.json` of your add-on.

```json
{
  "name": "my-project",
  "addons": ["@plone-collective/volto-image-editor"]
}
```

Do not add it to the top-level `package.json` of the Volto app.

(install-volto-start-label)=

## 🚀 Start Volto

Start Volto, or build it, as you usually do.

```shell
pnpm start
```

The image fields of the site now show an {guilabel}`Edit image` button below the preview of the image.
The add-on registers its file widget for `widget: file` and `type: object`, and for the `File` and `Image` field factories.
The image of an Image, and a lead image, both get the button.

```{image} /_static/screenshots/volto-image-field.png
:alt: The edit form of an Image in Volto, with the preview of the image, the Edit image button, and the Image design field.
```

(install-volto-backend-label)=

## 🐍 Install the backend add-on

The add-on works alone.
The editor then saves the flattened image only, and offers no background removal on the server.

Install `collective.imageeditor` on the Plone site to keep the layers of an image, remove backgrounds, and set the editor up in a control panel.
{doc}`install-backend` shows how.
The form of an Image then shows the {guilabel}`Image design` field, which tells you how many layers the image keeps.

(install-volto-configure-label)=

## ⚙️ Configure the editor

Set the defaults of the editor in the configuration of your add-on, in `config.settings.imageEditor`.
Keep the settings that another add-on set before.

```ts
import type { ConfigType } from '@plone/registry';

export default function applyConfig(config: ConfigType) {
  config.settings.imageEditor = {
    ...config.settings.imageEditor,
    exportFormat: 'image/webp',
    exportQuality: 85,
  };
  return config;
}
```

Restart Volto to apply the change.
The control panel of `collective.imageeditor` has the last word on the settings it covers.
{doc}`customize-and-theme` shows more, and {ref}`configuration-frontend-label` lists every setting.

(install-volto-verify-label)=

## ✅ Verify

1.  Log in, and open the edit form of an Image.
1.  Select {guilabel}`Edit image` below the image field.

The editor opens over the page, with the image as its first layer.
