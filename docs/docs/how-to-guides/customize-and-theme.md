---
myst:
  html_meta:
    "description": "Set the defaults of the image editor in code, restyle it with CSS custom properties, and give it your own color picker."
    "property=og:description": "Set the defaults of the image editor in code, restyle it with CSS custom properties, and give it your own color picker."
    "property=og:title": "Customize and theme the editor"
    "keywords": "Plone, Volto, Plone Aurora, image editor, theming, CSS custom properties, color picker"
---

# 🎨 Customize and theme the editor

This guide shows you how to customize the editor in the code of your project.
You set its defaults, change its colors and sizes, and replace its color picker.

(customize-defaults-label)=

## ⚙️ Set the defaults in code

Both frontend add-ons read the defaults of the editor from `config.settings.imageEditor`.
Set them in the configuration of your project's add-on.
Keep the settings that another add-on set before.

`````{tab-set}
:sync-group: frontend

````{tab-item} Volto
:sync: volto

```ts
import type { ConfigType } from '@plone/registry';

export default function applyConfig(config: ConfigType) {
  config.settings.imageEditor = {
    ...config.settings.imageEditor,
    tools: {
      shapes: true,
      backgroundRemoval: true,
    },
    colors: ['#000000', '#ffffff', '#8a1538', '#007eb1', '#2e8540', '#f29f05'],
    canvasPresets: [
      { label: 'Hero banner', width: 1600, height: 600 },
      { label: 'Social card', width: 1200, height: 630 },
    ],
    fonts: ['"Open Sans", sans-serif', 'Georgia, serif'],
    exportFormat: 'image/webp',
    exportQuality: 85,
  };
  return config;
}
```
````

````{tab-item} Plone Aurora
:sync: aurora

```ts
import type { ConfigType } from '@plone/registry';

export default function install(config: ConfigType) {
  config.settings.imageEditor = {
    ...config.settings.imageEditor,
    tools: {
      shapes: true,
      backgroundRemoval: true,
    },
    colors: ['#000000', '#ffffff', '#8a1538', '#007eb1', '#2e8540', '#f29f05'],
    canvasPresets: [
      { label: 'Hero banner', width: 1600, height: 600 },
      { label: 'Social card', width: 1200, height: 630 },
    ],
    fonts: ['"Open Sans", sans-serif', 'Georgia, serif'],
    exportFormat: 'image/webp',
    exportQuality: 85,
  };
  return config;
}
```
````
`````

Restart the frontend to apply the change.
{ref}`configuration-frontend-label` lists every setting.
When `collective.imageeditor` is installed, the settings of its control panel take precedence over these defaults.
{doc}`configure-the-editor` shows the control panel.

(customize-theme-label)=

## 🎨 Restyle the editor

The editor exposes its colors, borders, radius, and panel widths as CSS custom properties on `.ie-editor`.
Set them in the styles of your project.

```css
.ie-editor {
  --ie-accent: #8a1538;
  --ie-accent-soft: #f6e8ec;
  --ie-accent-strong: #6d102c;
  --ie-bg: #f4f5f7;
  --ie-panel-bg: #ffffff;
  --ie-border: #d0d4da;
  --ie-text: #1f2328;
  --ie-muted: #5c6370;
  --ie-radius: 6px;
  --ie-layers-width: 18rem;
  --ie-side-width: 18rem;
}
```

(customize-color-picker-label)=

## 🖌️ Give the editor your own color picker

Each frontend add-on gives the editor the color picker of its frontend.
Volto uses `PloneColorPicker`, built on `@plone/components`.
Plone Aurora uses the color picker of Quanta.

To embed `ImageEditor` in another React application, pass your own color picker in the `components` prop.
A picker with a popover must render it inside `portalContainer`, the modal dialog of the editor, to be usable.

```tsx
import { ImageEditor } from '@plone-collective/image-editor-core';
import type { ColorPickerProps } from '@plone-collective/image-editor-core';

// A swatch per color of the palette. A picker with a popover must render
// it inside `portalContainer`, the editor's modal dialog, to be usable.
function MyColorPicker({ label, value, onChange, palette }: ColorPickerProps) {
  return (
    <div role="group" aria-label={label}>
      {palette.map((color) => (
        <button
          key={color}
          type="button"
          aria-label={color}
          aria-pressed={color === value}
          style={{ background: color, width: 24, height: 24 }}
          onClick={() => onChange(color)}
        />
      ))}
    </div>
  );
}

export function MyEditor(props: { src: string; onClose: () => void }) {
  return (
    <ImageEditor
      src={props.src}
      components={{ ColorPicker: MyColorPicker }}
      onSave={() => props.onClose()}
      onCancel={props.onClose}
    />
  );
}
```
