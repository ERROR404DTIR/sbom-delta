# sbom-delta

![Banner](assets/banner.svg)

Compare CycloneDX or SPDX JSON inventories and list added and removed package/version identities.

## Run
Python 3.9+, no dependencies.

```bash
python3 main.py before.json after.json
```

Supports CycloneDX `components` and SPDX `packages` arrays. This is a comparison aid, not a vulnerability scanner or complete schema validator.

## Tests
```bash
python3 -m unittest discover -s tests -v
```

MIT License.