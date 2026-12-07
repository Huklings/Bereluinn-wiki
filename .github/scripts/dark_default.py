"""Make dark mode the default look of the wiki.

The Quartz darkmode plugin has no option for this: a first-time visitor gets
light mode if their system prefers light, otherwise dark. This replaces that
check so first-time visitors get dark. Anyone who has clicked the sun/moon
toggle keeps their own choice (it is saved in their browser).

Usage: python3 -I dark_default.py <quartz dir>
Fails the build if the plugin code has changed and the patch no longer fits.
"""
import pathlib
import sys

OLD = 'window.matchMedia("(prefers-color-scheme: light)").matches?"light":"dark"'
NEW = '"dark"'

root = pathlib.Path(sys.argv[1]) / "node_modules" / "@quartz-community" / "darkmode" / "dist"
patched = 0
for path in root.rglob("*.js"):
    text = path.read_text(encoding="utf-8")
    if OLD in text:
        path.write_text(text.replace(OLD, NEW), encoding="utf-8")
        patched += 1
if patched == 0:
    sys.exit(f"dark_default: pattern not found under {root}; darkmode plugin changed")
print(f"dark_default: patched {patched} file(s)")
