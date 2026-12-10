# Fix GitHub Actions optional browser-test import

GitHub Actions failed while loading `tests/test_direct_frame_and_labels.py`:
`ModuleNotFoundError: No module named playwright`. This is a test-discovery/dependency issue, not evidence of a failed Lean proof or failed note-coordinate assertion.

## Update one file

1. Download and **Extract All** the repair ZIP.
2. In GitHub Desktop, choose **Repository → Show in Explorer**.
3. Copy the extracted `tests/test_direct_frame_and_labels.py` into the repository's `tests` folder, **replacing the existing file**. Keep `.git` untouched.
4. Commit with summary `Make Playwright browser checks optional in GitHub CI`.
5. Click **Push origin** and open GitHub Actions.

## Behavior

- Standard unittest discovery runs dependency-free source smoke checks, with browser test reported **skipped**. It does **not** install Playwright or imply browser QA ran in GitHub Actions.
- Optional full browser QA can be run in an environment with Playwright + Chromium installed using:
  `RUN_BROWSER_TESTS=1 python -m unittest discover -s tests -p 'test_direct_frame_and_labels.py' -v`
  In Windows PowerShell, set `$env:RUN_BROWSER_TESTS='1'` first.
- This ZIP changes no website HTML, JavaScript, research module, or Lean proof.
