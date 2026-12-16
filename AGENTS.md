# AGENTS.md

Guidance for coding agents working in this repository. `CLAUDE.md` is a symbolic link to this file.

## What this repository is

plone-image-editor: a layered, accessible image editor for the image fields of Plone content, in Volto and Plone Aurora sites.
It is published as four packages, released together with one version (`version.txt`):

| Package | Folder | Registry |
| --- | --- | --- |
| `collective.imageeditor` (Plone add-on) | `packages/collective-imageeditor` | PyPI |
| `@plone-collective/image-editor-core` (the editor, shared by both add-ons) | `packages/image-editor-core` | npm |
| `@plone-collective/volto-image-editor` (Volto add-on) | `packages/volto-image-editor` | npm |
| `@plone-collective/aurora-image-editor` (Plone Aurora add-on) | `packages/aurora-image-editor` | npm |

The repository follows the **repoplone 2.x** layout, described in `repository.toml`:

- `packages/` holds the packages.
- `backend/` is the `demo` Plone project, the app that installs `collective.imageeditor` from `packages/` through `mx.ini`, and owns the acceptance layer `demo.testing.ACCEPTANCE_TESTING`. It is not published.
- `volto/` is the Volto app. `make install` checks out Volto in `volto/core` (from `volto/mrs.developer.json`), and its pnpm workspace installs the core and the Volto add-on from `../packages/`. It is not published.
- `aurora/` is the Plone Aurora app, with its own pnpm workspace, which installs the core and the Aurora add-on from `../packages/`. It is not published.
- `docs/` is the Sphinx documentation, in MyST Markdown.

Put code in the package it belongs to: editor behavior in `image-editor-core`, and only the glue to Volto or Aurora in their add-ons.
The add-ons must work in any Plone project, so anything only the demo site needs belongs in `backend/src/demo`, `volto/` or `aurora/`, never in `packages/`.
`schema.json` exists twice, in `packages/image-editor-core` and in `collective.imageeditor`'s `design` folder: change both, a test of the core keeps them equal.

## Commands

Always use the `make` targets; never call `pip`, `uv pip`, `uv add`, `pnpm install` or `pnpm start` directly. From the root of the repository:

| Task | Command |
| --- | --- |
| Install everything | `make install` |
| Backend | `make backend-install`, `make backend-create-site`, `make backend-start` (port 8080) |
| Volto app | `make volto-install`, `make volto-start` (port 3000) |
| Aurora app | `make aurora-install`, `make aurora-start` (port 3100) |
| Format / lint | `make format`, `make lint` |
| Tests | `make test` (the add-on and the demo, and the unit tests of the core and both add-ons) |
| i18n | `make i18n` |
| Storybook | `make storybook-start`, `make storybook-build`, `make storybook-test` |
| Container images | `make build-images`; the local stack with `make stack-*` |

`make help` lists every target.
In `backend/`: `make typecheck` (mypy), `make check-pragmas` and `make test-coverage` (the add-on keeps 100% branch coverage).
In `volto/` and `aurora/`: `make typecheck` and `make ci-test`.

The Python virtual environment is `.venv`, at the root of the repository; the documentation builds with it too.

### Acceptance tests

Playwright, in `volto/acceptance/tests` and `aurora/acceptance/tests`, against the `demo.testing.ACCEPTANCE_TESTING` layer. In three shells:

```shell
make acceptance-backend-start
make acceptance-volto-dev-start
make acceptance-volto-test
```

`make acceptance-aurora-dev-start` and `make acceptance-aurora-test` do the same for Plone Aurora.
Install the browser once with `make -C volto install-acceptance`. Do not add Cypress tests.

### Container images

Every Dockerfile builds from the **root** of the repository, so it can copy the packages next to its app: `docker build . -f backend/Dockerfile`.

## Change log

Every change that touches a package, an app or the repository needs a news fragment; CI runs `repoplone changelog check`.

| Area | News folder |
| --- | --- |
| `collective.imageeditor` | `packages/collective-imageeditor/news/` |
| `@plone-collective/image-editor-core` | `packages/image-editor-core/news/` |
| `@plone-collective/volto-image-editor` | `packages/volto-image-editor/news/` |
| `@plone-collective/aurora-image-editor` | `packages/aurora-image-editor/news/` |
| Repository (CI, apps, docs) | `news/` |

- Name a fragment `<issue>.<type>`, or `+<slug>.<type>` without an issue. Types: `breaking`, `feature`, `bugfix`, `internal`, `documentation`, and `tests` in the packages (not in the root `news/`).
- Write in English, past tense, one paragraph, ending with the author's GitHub handle (`@handle`).
- The root `CHANGELOG.md` has one section per package, named after the package, and a `Project` section; the names come from `towncrier.section` in `repository.toml`. Never edit change logs by hand: `repoplone release` builds them.
- Releases are cut by a maintainer with `repoplone release`. Do not bump versions or tag.

## Python (backend and `collective.imageeditor`)

- Python 3.11 or later; Ruff for formatting and linting, `zpretty` for XML and ZCML, mypy for types. Run `make format` before committing.
- Annotate every signature, and write docstrings in reStructuredText (`:param:`, `:returns:`, `:raises:`).
- Use `plone.api` rather than direct Zope or CMF access.
- Tests use pytest with `pytest-plone` fixtures. Read a sibling test and its `conftest.py` before writing a new one, and follow their shape. The add-on's tests live in `packages/collective-imageeditor/tests`, the demo's in `backend/tests`.
- A `# pragma: no cover` needs a reason on the same line; `make check-pragmas` enforces it.
- A change to a GenericSetup profile needs an upgrade step and a bump of the profile version in `metadata.xml`.
- ZCML changes need a restart of the backend.

## TypeScript and React (the core and both add-ons)

- Use TypeScript for new code, functional components with hooks, and follow the rules of hooks. Keep components small and focused; prefer immutable data, optional chaining and nullish coalescing.
- The core has no Volto or Aurora dependency: keep it that way.
- The Volto version is the tag in `volto/mrs.developer.json`; check the [Volto documentation](https://6.docs.plone.org/volto/index.html) for that version before using an API. In the Volto add-on, use Volto's own components and utilities, and take types from `@plone/types`.
- After changing the Volto tag, keep `"webpack": "catalog:"` in `pnpm.overrides`, check that `volto/pnpm-lock.yaml` resolves a single webpack version, and run `make storybook-build`.
- Unit tests use Vitest. Stories (`*.stories.tsx`) live next to their components.

## Internationalization

- Code identifiers are in English.
- Every UI string is translatable; no hardcoded text. The core's texts are in `packages/image-editor-core/src/i18n/locales/`, one JSON file per language. The Volto add-on uses `defineMessages` and `useIntl`, the Aurora add-on `useTranslation` with its catalogs in `packages/aurora-image-editor/locales/`, and the backend the `collective.imageeditor` i18n domain.
- Run `make i18n` after adding or changing a message and commit the updated catalogs; CI fails when they are out of sync.

## Documentation

- The README at the root gives the overview of the editor and the instructions for contributors; its section titles carry an emoji. The READMEs of the packages are their pages on PyPI and npm: installation for end users, and a link back to the repository. `backend/README.md` describes the app.
- `docs/` follows the [Plone documentation style guide](https://6.docs.plone.org/contributing/documentation/index.html): one sentence per line, and the Diátaxis sections (tutorials, how-to guides, reference, concepts). `make -C docs build` and `make -C docs vale` must pass.
- Screenshots in `docs/docs/_static/screenshots/` are generated by `make docs-screenshots` (`docs/scripts/capture_screenshots.py`), never captured by hand. A new screenshot is a new step of that script. A site runs one frontend, so installation guides split by frontend, each pointing to the other.
- Describe features concretely ("Crops the image, with presets for many aspect ratios"), not by name alone ("Crop").
- To install the editor, recommend `make install` and `make volto-start` or `make aurora-start`, never `pnpm install` or `pnpm start`.
- When documenting how to add a frontend add-on to a project, point to the `package.json` of the project's policy add-on, in its `packages/` folder, and to its `addons` array; never the top-level `package.json`.
- Never edit the paragraph about Cookieplone (it starts with **Generated using**).
- When the layout, a command or a workflow changes, update the READMEs and `docs/` in the same change.

## Working rules

- Check the official documentation (Plone, Volto, Plone Aurora, repoplone) before writing code or commands. When none exists, say so and label the approach as experimental.
- Use official APIs and framework conventions; no temporary workarounds.
- Claim something works only after running it: a passing test, a command that exits 0, a build that completes. A green suite proves a behavior change only if a test fails without it.
- If the same approach fails twice, stop and reassess instead of repeating it.
- Comment the why of non-obvious code, not the what.
