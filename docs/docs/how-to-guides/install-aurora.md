---
myst:
  html_meta:
    "description": "Add the image editor to the image fields of a Plone site with Plone Aurora."
    "property=og:description": "Add the image editor to the image fields of a Plone site with Plone Aurora."
    "property=og:title": "Install the add-on in a Plone Aurora project"
    "keywords": "Plone, Plone Aurora, image editor, install"
---

# 🌅 Install the add-on in a Plone Aurora project

This guide shows you how to add the image editor to the image fields of a Plone site with {term}`Aurora`.
The add-on needs Plone Aurora with `@plone/cmsui`, which uses React 19.
It is developed and tested with Plone Aurora 1.0.0-alpha.38.

A site runs either Volto or Plone Aurora.
If your site runs Volto, follow {doc}`install-volto` instead.

(install-aurora-dependency-label)=

## 📦 Add the dependency

Your Plone Aurora app registers add-ons in `registry.config.ts`.
Add `@plone-collective/aurora-image-editor` to the dependencies of your project's add-on, `my-project` in this guide.
Run the command from the folder of your Plone Aurora app.

```shell
pnpm --filter my-project add @plone-collective/aurora-image-editor
```

List the package in the `addons` key of the `package.json` of your add-on.

```json
{
  "name": "my-project",
  "addons": ["@plone-collective/aurora-image-editor"]
}
```

Your project's add-on must be in `registry.config.ts`, after the add-ons of Plone Aurora.
Its image widget then replaces the one of the CMS UI.

```ts
import { addons } from '@plone/aurora/registry.config';

addons.push('my-project');

export { addons };
```

(install-aurora-start-label)=

## 🚀 Start Plone Aurora

Start Plone Aurora, or build it, as you usually do.

```shell
pnpm start
```

The start command regenerates the loaders of the add-ons.
The image fields of the CMS UI now show an {guilabel}`Edit image` button below the image.

```{image} /_static/screenshots/aurora-image-field.png
:alt: The edit form of an Image in Plone Aurora, with the image, the Edit image button, and the Image design field.
```

(install-aurora-backend-label)=

## 🐍 Install the backend add-on

The add-on works alone.
The editor then uses its defaults, saves the flattened image only, and offers no background removal on the server.

Install `collective.imageeditor` on the Plone site to keep the layers of an image, remove backgrounds, and set the editor up in a control panel.
{doc}`install-backend` shows how.

The add-on reaches the backend through three resource routes of the Plone Aurora app.
The browser calls them instead of the REST API.
They use the Plone client of the request, with the credentials of the user.

| Route | Calls |
| --- | --- |
| `GET /@image-editor-settings` | `@image-editor-settings` of the site |
| `POST /@image-editor-remove-background/<content path>` | `<content path>/@remove-background` |
| `GET /@image-editor-asset/<content path>/@@image-design-asset/<sha256>` | the picture of a layer stored with a design |

(install-aurora-verify-label)=

## ✅ Verify

1.  Log in, and open the edit form of an Image at `/@@edit/<path>`.
1.  Select {guilabel}`Edit image` below the image field.

The editor opens over the page, with the image as its first layer.
With `collective.imageeditor`, the form also shows the {guilabel}`Image design` field, which tells you how many layers the image keeps.
The control panel of `collective.imageeditor` is at `/@@controlpanel/image-editor`.
