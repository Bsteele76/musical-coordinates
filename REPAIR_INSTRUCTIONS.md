# GitHub Browser Workflow Repair — Ubuntu 24.04

## What failed

GitHub Actions tried to install Chromium using Playwright 1.57.0 on Ubuntu 26.04 (`ubuntu-latest`). The logs show `Playwright does not support chromium on ubuntu26.04-x64`. The browser tests never ran.

## What this update changes

Only `.github/workflows/browser-integration.yml`: pins the browser-test runner from `ubuntu-latest` to `ubuntu-24.04`. No website, audio, musical-coordinate, or research source files are changed. The existing Playwright version and all test commands remain unchanged.

## Install with GitHub Desktop

1. Download this ZIP and choose Extract All.
2. Open GitHub Desktop and choose Repository > Show in Explorer.
3. In the repository root, open `.github` then `workflows`. (In Windows Explorer, `.github` may be hidden.)
4. Copy the extracted `.github/workflows/browser-integration.yml` into the repository's `.github/workflows` folder, replacing the original file. Do not copy the entire extracted directory over the repository. Do not alter `.git`.
5. In GitHub Desktop confirm **one changed file**: `.github/workflows/browser-integration.yml`.
6. Commit summary: `Pin browser integration runner to Ubuntu 24.04`. Then Commit to main and Push origin.
7. Open https://github.com/Bsteele76/musical-coordinates/actions and check `Browser integration — musical information preservation` for a green result, as well as your existing Lean/Python and Pages checks.

## Verification boundaries

The ZIP was checked for integrity and confirmed to have the intended runner change only. The browser job cannot be certified as passing on GitHub until the next Actions run. Its current result is a setup failure, not evidence that the website or mathematical proofs are incorrect.

Reference: https://playwright.dev/python/docs/intro
