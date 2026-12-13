# This program is free software; you can redistribute it and/or
# modify it under the terms of the GNU General Public License
# as published by the Free Software Foundation; either version 2
# of the License, or (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#

#Stores variables of Blender versions supported by the plugin, easier to read in other files.
import bpy

ver_2_8_0 = bpy.app.version >= (2,8,0) and bpy.app.version < (3,0,0)

ver_3_0_0 = bpy.app.version >= (3,0,0) and bpy.app.version < (3,5,0)

ver_3_5_0 = bpy.app.version >= (3,5,0) and bpy.app.version < (4,0,0)

ver_4_0_0 = bpy.app.version >= (4,0,0) and bpy.app.version < (4,1,0)

ver_4_1_0 = bpy.app.version >= (4,1,0) and bpy.app.version < (5,0,0)

ver_5_0_0 = bpy.app.version >= (5,0,0) # Update once new version of Blender comes out that breaks things.


v = bpy.app.version

#If these are true, use the deprecated api funcs, even in blender versions that deprecate but do not remove said api functions, e.g. 4.0+
COMPAT_FONT_SIZE = v >= (2,8,0) and v < (4,0,0)
COMPAT_SPECULAR = v >= (2,8,0) and v < (4,0,0)
COMPAT_3D_UNIFORM_COLOR = v >= (2,8,0) and v <(3,5,0)
COMPAT_EMISSION = v >= (2,8,0) and v <(4,0,0)
COMPAT_CALC_NORMALS = v >= (2,8,0) and v <(4,0,0)
COMPAT_AUTO_SMOOTH = v >= (2,8,0) and v <(4,1,0)
COMPAT_CALC_NORMALS_SPLIT = v >= (2,8,0) and v <(4,1,0)
COMPAT_BGL = v >= (2,8,0) and v <(5,0,0)
COMPAT_FCURVES = v >= (2,8,0) and v <(5,0,0)

# -----------------------------------------------------------------------------
#
