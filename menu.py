import nuke
import os

# RELIGHT_3D
gizmo_path = os.path.join(os.path.expanduser("~"), ".nuke")

if os.path.exists(os.path.join(gizmo_path, "RELIGHT_3D.gizmo")):
    nuke.pluginAddPath(gizmo_path)

    nuke.load("RELIGHT_3D")

    nuke.menu("Nodes").addCommand(
        "Relight/RELIGHT_3D",
        lambda: nuke.createNode("RELIGHT_3D")
    )
