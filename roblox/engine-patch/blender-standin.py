#!/home/user/bvenv/bin/python
"""Stand-in for the `blender` command using the bpy module (no Blender install here).
Handles: -b/--background, --factory-startup, -P/--python FILE, --python-expr EXPR, a .blend file, and `-- args`."""
import sys, runpy
args = sys.argv[1:]
rest = []
if '--' in args:
    i = args.index('--'); rest = args[i:]; args = args[:i]
script = expr = blend = None
i = 0
while i < len(args):
    a = args[i]
    if a in ('-P', '--python'): script = args[i + 1]; i += 2; continue
    if a == '--python-expr': expr = args[i + 1]; i += 2; continue
    if a.endswith('.blend'): blend = a
    i += 1
import bpy
if blend: bpy.ops.wm.open_mainfile(filepath=blend)
sys.argv = ['blender'] + sys.argv[1:]
try:
    if expr: exec(compile(expr, '<expr>', 'exec'), {'__name__': '__main__'})
    if script: runpy.run_path(script, run_name='__main__')
except SystemExit as e:
    sys.exit(e.code)
