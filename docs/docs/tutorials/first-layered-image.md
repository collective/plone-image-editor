---
myst:
  html_meta:
    "description": "Run the demo of Plone Image Editor, add text and a shape to a picture, and edit its layers again later."
    "property=og:description": "Run the demo of Plone Image Editor, add text and a shape to a picture, and edit its layers again later."
    "property=og:title": "Make your first layered image"
    "keywords": "Plone, Volto, image editor, tutorial, layers"
---

# 🖼️ Make your first layered image

In this tutorial, we will run the demo of this repository and make an image with three layers: a picture, a shape, and a headline.
Then we will open the image again, and find its layers as we left them.

The demo is a Plone site with `collective.imageeditor` installed, and the Volto app of this repository.

(first-layered-image-requirements-label)=

## 📋 Check the requirements

You need these tools on your computer:

-   Git, GNU Make, and [jq](https://jqlang.org/)
-   [uv](https://docs.astral.sh/uv/)
-   Node.js 24, with pnpm through Corepack

You also need a picture, as a PNG, JPEG, WebP, or GIF file.

(first-layered-image-install-label)=

## 📦 Install the demo

Clone the repository, and install the backend and both apps.

```shell
git clone https://github.com/collective/plone-image-editor.git
cd plone-image-editor
make install
```

The first install takes several minutes.
It checks out Volto and installs the dependencies of every package.

(first-layered-image-start-label)=

## 🚀 Start the demo

Create the Plone site once.

```shell
make backend-create-site
```

Start the backend.

```shell
make backend-start
```

In a second terminal session, start Volto.

```shell
make volto-start
```

Volto is ready when the terminal shows `Compiled successfully`.
Open `http://localhost:3000/login` in your browser, and log in with `admin` as user name and password.

(first-layered-image-add-label)=

## ➕ Add an image

1.  Select the {guilabel}`Add` button of the toolbar, then {guilabel}`Image`.
1.  Type a title, such as `Summer sale`.
1.  Drop your picture on the {guilabel}`Image` field, or select it from your computer.

The field shows a preview of the picture, with an {guilabel}`Edit image` button below it.

```{image} /_static/screenshots/volto-image-field.png
:alt: The edit form of an Image in Volto, with the preview of the picture and the Edit image button below it.
```

(first-layered-image-edit-label)=

## ✏️ Add a shape and a headline

1.  Select {guilabel}`Edit image`.
    The editor opens over the page, with your picture as its only layer.
1.  Select {guilabel}`Add a shape` in the toolbar, then {guilabel}`Star`.
1.  Drag the star to a corner of the picture.
1.  Select {guilabel}`Add text` in the toolbar.
1.  In the side panel, replace `Your text` with a headline, and choose a larger {guilabel}`Font size`.
1.  Drag the headline next to the star.

Notice the {guilabel}`Layers` list on the left: it shows the headline first, then the star, then your picture.
The layer at the top of the list is drawn over the others.

```{image} /_static/screenshots/volto-editor.png
:alt: The image editor with a picture, a star, and a headline as three layers, and the properties of the headline in the side panel.
```

(first-layered-image-save-label)=

## 💾 Save the image

1.  Select {guilabel}`Save` in the editor.
    The editor closes, and the preview shows the picture with the star and the headline.
1.  Select {guilabel}`Save` in the toolbar of Volto.

Between the two saves, notice the {guilabel}`Image design` field of the form.
It tells you that the image keeps three layers.

(first-layered-image-again-label)=

## 🔁 Edit the layers again

1.  Open the image, and select {guilabel}`Edit` in the toolbar.
1.  Select {guilabel}`Edit image`.

The editor opens with the three layers you made.
Move the headline, change its color, or hide the star with its eye button in the {guilabel}`Layers` list.
Then save the editor and the form again.

You made an image that you can keep editing.
To install the editor in your own site, follow {doc}`/how-to-guides/install-backend`, then the guide of your frontend.
