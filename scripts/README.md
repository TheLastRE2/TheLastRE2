# Badge generator

Regenerates the PRO label and the 24 achievement vault SVGs used by the profile README:

```bash
python3 scripts/build_badges.py
```

Output: `Images/pro-label.svg` and `Images/badges/01-*.svg` … `24-*.svg`.
Tier palettes and badge definitions live at the top of `scripts/build_badges.py`.
