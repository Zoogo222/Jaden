"""Acts like the `blender` command for the town engine, using Blender's official Python module (bpy)."""
import runpy, sys
args = sys.argv[1:]
if "--version" in args or "-v" in args:
    import bpy
    print("Blender %s" % bpy.app.version_string); sys.exit(0)
script = None
for i, a in enumerate(args):
    if a in ("--python", "-P") and i + 1 < len(args):
        script = args[i + 1]
        break
    if a == "--":
        break
import bpy  # noqa: F401  (starts Blender)
sys.argv = ["blender"] + args
if script:
    runpy.run_path(script, run_name="__main__")
