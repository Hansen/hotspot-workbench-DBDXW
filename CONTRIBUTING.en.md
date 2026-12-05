# Contributing and maintenance

[简体中文](CONTRIBUTING.md) | **English**

**Author / 作者：张怀森｜大冰的小屋**

Start with [getting started](docs/getting-started.en.md) and the [schema](references/monitoring.en.md). Include reproduction steps. Do not submit personal reports or third-party news datasets as fixtures.

## Local checks

UI dictionary tests require Node.js 20 or later for maintainers. Skill users only need Python.

```bash
node --test tests/i18n.test.cjs
python3 -m unittest discover -s scripts -p 'test_*.py'
python3 scripts/check_release.py
python3 scripts/demo.py --output demo.html
python3 scripts/package.py --output dist/music-hotspot-workbench.zip
```

Core scripts use the standard library. Tests are fictional and offline. Verify real provider availability and browser appearance separately; passing CI does not prove ongoing source availability. Local validation currently uses macOS + Python 3.9; CI is configured for Ubuntu/macOS/Windows + Python 3.11. Consult actual workflow results.

## Change requirements

- Retain “作者：张怀森｜大冰的小屋”, the MIT copyright notice, and third-party notices.
- Update Chinese and English documents together, including counterpart links and both help languages.
- Never convert collection failures to empty results, compare incompatible metrics, or refresh timestamps without recollecting.
- Keep topics isolated. Publishing changes need same-day isolation, snapshot idempotence, and entry refresh checks.
- Render external content safely, for example using `textContent`. Escape script terminators in embedded JSON.
- Explain the trigger, changed behavior, and verification in PRs. State what was not tested.

## Release process

Check documents and attribution, run tests, generate and inspect the offline demo, package, inspect for private data, and publish a versioned release with checksums. Changelogs describe implemented behavior only.
