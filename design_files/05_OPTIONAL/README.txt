OPTIONAL DESIGN BACKUP
Source files are the editable instructions that created the design.
The .py files are Python scripts for CAD generation, cut layout, checks,
renders and documents. They do not run on the ESP32. They are unnecessary
for Fusion import, manufacturing and assembly.

CSV files are plain tables. Excel or a text editor can open them.
Cut_key.csv maps numbers to names and DXF sheet positions.
Print_key.csv identifies each piece on each print bed before rearranging.
Part_positions_mm.csv lists model centroids and overall spans.

To regenerate in a separate working folder, put a copy of Source inside
a new directory named Trial41. From its parent run python Trial41/Source/
followed by make.py, nest.py, check.py, alt.py, and layout.py in turn.
Dependencies are CadQuery 2.7, ezdxf and reportlab. make.py writes mesh/
and profiles.json in the parent. Review any OVERLAP or MOTION log lines.
For images run blender -b -P Trial41/Source/render.py from that parent.
Convert full, bins, head, motor, rear, hopper and tube PNGs to matching
JPGs inside Trial41 before running python Trial41/Source/overview.py.
Layout positions are specified by part ID. Recheck the nesting if edited.
