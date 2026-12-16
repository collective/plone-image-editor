# Image editor: demo project

The `backend` app of this repository: `demo`, a Plone project to develop and try [`collective.imageeditor`](../packages/collective-imageeditor/).
It is not published.

`demo` installs the add-on from `../packages/collective-imageeditor`, through `mx.ini`.
Its profile, `demo:default`, installs `collective.imageeditor:default`.

`make create-site` creates the Plone site `Plone`, a Volto site with the demo profile, for the Volto app in `../volto` and the Aurora app in `../aurora`.
Set `DELETE_EXISTING=1` to recreate it.

## Development

From the root of the repository:

```shell
make backend-install
make backend-create-site
make backend-start
```

The virtual environment is in `.venv`, at the root of the repository.
The documentation in `../docs` builds with it too.

`make install-rembg`, run in this folder, adds the optional background removal engine to that environment.

`make test` runs the tests of the add-on, in `../packages/collective-imageeditor/tests`, and those of the demo project, in `tests`.
`make test-coverage` runs the add-on's with its coverage gate.
`make lint`, `make format` and `make typecheck` check both, and `make check-pragmas` checks the coverage pragmas of the add-on.

`make acceptance-backend-start` starts the backend of the acceptance tests of the Volto and Aurora apps on port 55001, with the layer `demo.testing.ACCEPTANCE_TESTING`: a Volto site with the add-on installed.

The container images build from the root of the repository, so they can copy the add-on next to the demo project:

```shell
docker build . -f backend/Dockerfile
```
