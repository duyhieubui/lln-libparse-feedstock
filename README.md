About lln-libparse-feedstock
============================

Feedstock license: [BSD-3-Clause](https://github.com/duyhieubui/lln-libparse-feedstock/blob/main/LICENSE.txt)

Home: https://pypi.org/project/lln-libparse/

Package license: Apache-2.0 AND ISC AND MIT

Summary: Python bindings for Yosys's Liberty file parser

Current build status
====================


<table><tr>
    <td>GitHub Actions</td>
    <td>
      <a href="https://github.com/duyhieubui/lln-libparse-feedstock/actions/workflows/conda-build.yml">
        <img src="https://github.com/duyhieubui/lln-libparse-feedstock/actions/workflows/conda-build.yml/badge.svg?event=push&branch=main">
      </a>
    </td>
  </tr>
</table>

Current release info
====================

| Name | Downloads | Version | Platforms |
| --- | --- | --- | --- |
| [![Conda Recipe](https://img.shields.io/badge/recipe-lln--libparse-green.svg)](https://anaconda.org/duyhieu/lln-libparse) | [![Conda Downloads](https://img.shields.io/conda/dn/duyhieu/lln-libparse.svg)](https://anaconda.org/duyhieu/lln-libparse) | [![Conda Version](https://img.shields.io/conda/vn/duyhieu/lln-libparse.svg)](https://anaconda.org/duyhieu/lln-libparse) | [![Conda Platforms](https://img.shields.io/conda/pn/duyhieu/lln-libparse.svg)](https://anaconda.org/duyhieu/lln-libparse) |

Installing lln-libparse
=======================

Installing `lln-libparse` from the `duyhieu/label/conda-forge` channel can be achieved by adding `duyhieu/label/conda-forge` to your channels with:

```
conda config --add channels duyhieu/label/conda-forge
conda config --set channel_priority strict
```

How to use
----------

<details>
<summary>With conda</summary>

```
conda install lln-libparse
```

</details>

<details>
<summary>With mamba</summary>

```
mamba install lln-libparse
```

</details>

<details>
<summary>With pixi</summary>

```
# for adding to your local project
pixi add lln-libparse
# for installing globally
pixi global install lln-libparse
```

</details>

Search package versions
-----------------------

It is possible to list all of the versions of `lln-libparse` available on your platform:

<details>
<summary>With conda</summary>

```
conda search lln-libparse --channel duyhieu/label/conda-forge
```

</details>

<details>
<summary>With mamba</summary>

```
mamba search lln-libparse --channel duyhieu/label/conda-forge
```

</details>

<details>
<summary>With pixi</summary>

```
pixi search lln-libparse --channel duyhieu/label/conda-forge
```

</details>

<details>
<summary>With mamba repoquery, which may provide more information</summary>

```
# Search all versions available on your platform:
mamba repoquery search lln-libparse --channel duyhieu/label/conda-forge

# List packages depending on `lln-libparse`:
mamba repoquery whoneeds lln-libparse --channel duyhieu/label/conda-forge

# List dependencies of `lln-libparse`:
mamba repoquery depends lln-libparse --channel duyhieu/label/conda-forge
```

</details>




Updating lln-libparse-feedstock
===============================

If you would like to improve the lln-libparse recipe or build a new
package version, please fork this repository and submit a PR. Upon submission,
your changes will be run on the appropriate platforms to give the reviewer an
opportunity to confirm that the changes result in a successful build. Once
merged, the recipe will be re-built and uploaded automatically to the
`duyhieu` channel, whereupon the built conda packages will be available for
everybody to install and use from the `duyhieu` channel.
Note that all branches in the duyhieubui/lln-libparse-feedstock are
immediately built and any created packages are uploaded, so PRs should be based
on branches in forks, and branches in the main repository should only be used to
build distinct package versions.

In order to produce a uniquely identifiable distribution:
 * If the version of a package **is not** being increased, please add or increase
   the [``build/number``](https://docs.conda.io/projects/conda-build/en/latest/resources/define-metadata.html#build-number-and-string).
 * If the version of a package **is** being increased, please remember to return
   the [``build/number``](https://docs.conda.io/projects/conda-build/en/latest/resources/define-metadata.html#build-number-and-string)
   back to 0.

Feedstock Maintainers
=====================

* [@duyhieubui](https://github.com/duyhieubui/)

