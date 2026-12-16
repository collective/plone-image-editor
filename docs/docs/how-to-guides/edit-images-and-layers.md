---
myst:
  html_meta:
    "description": "Add and arrange layers, style text, crop and adjust pictures, and edit animated GIFs in the image editor."
    "property=og:description": "Add and arrange layers, style text, crop and adjust pictures, and edit animated GIFs in the image editor."
    "property=og:title": "Edit images, layers, and GIFs"
    "keywords": "Plone, image editor, layers, crop, GIF"
---

# 🧱 Edit images, layers, and GIFs

This guide shows you how to compose an image from layers, crop and adjust its pictures, and edit animated GIFs.
Open the editor with {guilabel}`Edit image`, below the image field of a content item.

```{image} /_static/screenshots/volto-editor.png
:alt: The image editor, with the toolbar at the top, the Layers list on the left, the canvas in the middle, and the properties of the selected layer on the right.
```

(edit-images-add-label)=

## ➕ Add layers

Use the toolbar at the top of the editor.

-   {guilabel}`Add an image from your computer` adds a picture as a new layer.
    You can also drop a picture on the canvas, or paste one from the clipboard.
-   {guilabel}`Add an image from the site` adds a picture of an Image of the site.
-   {guilabel}`Add text` adds a text layer.
-   {guilabel}`Add a shape` adds a rectangle, an ellipse, a triangle, an arrow, a line, or a star.

(edit-images-arrange-label)=

## 🗂️ Arrange layers

The {guilabel}`Layers` list shows the top layer first.

-   To reorder a layer, select the up or down arrow of its row, or drag the row by its grip.
-   With the keyboard, press {kbd}`Alt+ArrowUp` or {kbd}`Alt+ArrowDown` in the list, or {kbd}`Ctrl+]` or {kbd}`Ctrl+[` anywhere in the editor.
-   To hide a layer, select its eye button.
-   To keep a layer from moving, select its padlock button.

(edit-images-move-label)=

## ↔️ Move, resize, and rotate

-   Drag a layer on the canvas.
    Snapping guides help you align it.
    Hold {kbd}`Alt` to move it without snapping, or {kbd}`Shift` to keep it on one axis.
-   Press the arrow keys to move the selected layer by one pixel, or {kbd}`Shift` with an arrow key to move it by ten.
-   Type exact values in the {guilabel}`Position and size` section of the side panel.

(edit-images-text-label)=

## 🔤 Style text

Select a text layer.
The side panel shows its content, font, size, line height, style, alignment, color, and highlight.

The color pickers show the colors of the site palette first.
In Volto, they are the color pickers of `@plone/components`, with a color area, a hue slider, and a hex field.
In Plone Aurora, they are the color pickers of Quanta.

(edit-images-crop-label)=

## ✂️ Crop and adjust a picture

1.  Select a picture layer, then {guilabel}`Crop` in the side panel.
    You can also double-click the picture.
1.  Choose an aspect ratio: {guilabel}`Free`, {guilabel}`Original`, `1:1`, `4:3`, `3:4`, `16:9`, or `9:16`.
1.  Drag the frame or its handles.
    With the keyboard, the arrow keys move the frame, and {kbd}`Alt` with an arrow key resizes it.
1.  Select {guilabel}`Apply crop`, or press {kbd}`Enter`.
    Press {kbd}`Escape` to cancel.

```{image} /_static/screenshots/editor-crop.png
:alt: The crop frame over a picture layer, with the aspect ratio choices and the Apply crop button in the side panel.
```

In the {guilabel}`Adjustments` section, change the brightness, contrast, saturation, hue, and blur of the picture.
The adjustments never change the stored picture.

(edit-images-gif-label)=

## 🎞️ Edit an animated GIF

An animated GIF is a layer like any other picture.

1.  Upload a GIF to the image field, or add a GIF as a layer.
1.  Crop it, rotate it, adjust its colors, edit its background, or add text and shapes over it.
1.  Keep the {guilabel}`Output format` of the canvas at {guilabel}`Same as the original`, or choose {guilabel}`GIF`.
1.  Select {guilabel}`Save`.

The editor draws every layer on every frame of the GIF.
It saves a looping GIF that keeps the delays between frames and the transparency.
