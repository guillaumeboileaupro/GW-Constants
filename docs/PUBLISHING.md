# Publishing to PyPI

Create a GitHub Actions pending Trusted Publisher in the PyPI account that
will own the project. Enter these values:

| PyPI field | Value |
| --- | --- |
| PyPI project name | `gw-constants` |
| Owner | `guillaumeboileaupro` |
| Repository name | `GW-Constants` |
| Workflow name | `publish-pypi.yml` |
| Environment name | `pypi` |

See [PyPI's pending publisher instructions](https://docs.pypi.org/trusted-publishers/creating-a-project-through-oidc/).
Configure the GitHub environment `pypi` to allow deployment from release
tags. Restrict who can create release tags and configure required reviewers
where supported by the repository's plan.

GitHub requires the workflow on the default branch before it accepts a
manual dispatch. Once the workflow is there, dispatch it on the approved
release tag whose version matches the catalog (for example
`gh workflow run publish-pypi.yml --ref v0.1.0`). The build validates the
packages and preserves the wheel and source distribution as workflow
artifacts. The publish job uses Trusted Publishing and uploads attestations
for those exact files. Download those artifacts for any detached OpenPGP
signatures.
