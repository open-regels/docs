#!/bin/sh
# Compiles requirements.txt and requirements-dev.txt from pyproject.toml, with a hash for
# every package, and keeps the current pins unless told otherwise. The `audit` check runs
# this on Linux and fails on any difference. To change the pins, use update-requirements.sh,
# which runs this in Docker: the result depends on the platform.
set -eu
pip-compile "$@" --generate-hashes --allow-unsafe --strip-extras \
  --output-file requirements.txt pyproject.toml
# Constrained by the file above, so the tests run with the versions that build the site.
pip-compile "$@" --generate-hashes --allow-unsafe --strip-extras --extra dev \
  --constraint requirements.txt --output-file requirements-dev.txt pyproject.toml
