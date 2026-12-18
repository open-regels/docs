#!/bin/sh
# Compiles the requirements on Linux, in Docker, leaving out every version younger than
# 14 days. Run it after a change to pyproject.toml. Options go to pip-compile:
#   sh update-requirements.sh --upgrade-package zensical
#
# PIP_UPLOADED_PRIOR_TO is for the compile only. pip before 26.1 does not know it in this
# form, and pip before 26.0 ignores it without a word, so pip comes first, at a fixed
# version. It is a variable and not an option, because pip-compile writes options into the
# header of both files, which breaks the `audit` check and makes Renovate give up on them.
set -eu
cd "$(dirname "$0")"
# pwd -W gives Docker a Windows path in Git Bash; elsewhere it fails and pwd is right.
here=$(pwd -W 2>/dev/null || pwd)
MSYS_NO_PATHCONV=1 docker run --rm -v "$here:/w" -w /w \
  -e PIP_ROOT_USER_ACTION=ignore -e PIP_DISABLE_PIP_VERSION_CHECK=1 \
  python:3.14.3-slim@sha256:5e59aae31ff0e87511226be8e2b94d78c58f05216efda3b07dbbed938ec8583b \
  sh -c 'pip install -q pip==26.3 pip-tools==7.6.2 &&
    PIP_UPLOADED_PRIOR_TO=P14D sh ./compile-requirements.sh "$@" > /dev/null 2>&1 || { echo "pip-compile failed; run compile-requirements.sh on Linux to see why" >&2; exit 1; }' sh "$@"
