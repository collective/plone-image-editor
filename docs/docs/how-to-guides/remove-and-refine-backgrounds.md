---
myst:
  html_meta:
    "description": "Remove the background of a picture in the image editor, and refine it with the magic wand and the brush."
    "property=og:description": "Remove the background of a picture in the image editor, and refine it with the magic wand and the brush."
    "property=og:title": "Remove and refine backgrounds"
    "keywords": "Plone, image editor, background removal, rembg, magic wand"
---

# 🪄 Remove and refine backgrounds

This guide shows you how to remove the background of a picture layer, and how to refine the result by hand.
Select a picture layer: the {guilabel}`Background` section of the side panel has the tools.

The editor never changes the picture itself.
It keeps what you erase in the {term}`alpha mask` of the layer.
You can restore it at any time.

(remove-backgrounds-auto-label)=

## 🤖 Remove a background automatically

Automatic removal needs `collective.imageeditor` with its `rembg` extra on the server, and {guilabel}`Background removal` checked in its control panel.
{doc}`install-backend` shows how.

1.  Select a picture layer.
1.  Select {guilabel}`Remove background`.

The server removes the background with rembg.
The editor keeps the result as the alpha mask of the layer.
Refine the edges it missed with the magic wand and the brush.

(remove-backgrounds-refine-label)=

## 🪄 Refine with the magic wand and the brush

The magic wand and the brush work without the backend add-on.

1.  Select a picture layer, then {guilabel}`Magic wand & eraser`.
1.  Choose a tool.

    | Tool | What it does |
    | --- | --- |
    | {guilabel}`Wand erase` | Hover over the picture to see the region of similar color, outlined in red, then select it to make it transparent. |
    | {guilabel}`Wand restore` | Select an erased region to make it opaque again. |
    | {guilabel}`Eraser` | Paint to erase pixels. |
    | {guilabel}`Restore brush` | Paint over transparent pixels to bring the picture back. |

1.  Set the {guilabel}`Tolerance` of the wand, from 0 to 100 percent, to widen or narrow the region it selects.
    For the brushes, set the {guilabel}`Brush size`, from 1 to 150 pixels, and its {guilabel}`Brush shape`, a circle or a square.
1.  Select {guilabel}`Done`, or press {kbd}`Escape`.

```{image} /_static/screenshots/editor-background.png
:alt: The magic wand and eraser mode of the editor, with the Wand erase, Wand restore, Eraser, and Restore brush tools, and the Tolerance slider.
```

Each selection of the wand, and each stroke of a brush, is a step that {kbd}`Ctrl+Z` undoes and {kbd}`Ctrl+Shift+Z` redoes.

(remove-backgrounds-restore-label)=

## ↩️ Restore the background

Select {guilabel}`Restore background`.
The editor clears the alpha mask of the layer, and the whole picture shows again.

```{tip}
To keep the transparency in the saved image, set the background of the canvas to transparent, and save as PNG, WebP, or GIF.
JPEG has no transparency, and fills it with white.
```
