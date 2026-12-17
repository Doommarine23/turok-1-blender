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

v = bpy.app.version

#If these are true, use the deprecated api funcs, even in blender versions that deprecate but do not remove said api functions, e.g. 4.0+
COMPAT_FONT_SIZE = v >= (2,8,0) and v < (4,0,0) # input for function changed

COMPAT_SPECULAR = v >= (2,8,0) and v < (4,0,0) # naming convention change

COMPAT_3D_UNIFORM_COLOR = v >= (2,8,0) and v < (3,5,0) # naming convention change

COMPAT_EMISSION = v >= (2,8,0) and v < (4,0,0) # naming convention change

COMPAT_CALC_NORMALS = v >= (2,8,0) and v < (4,0,0) # removed

COMPAT_AUTO_SMOOTH = v >= (2,8,0) and v < (4,1,0) # removed

COMPAT_CALC_NORMALS_SPLIT = v >= (2,8,0) and v < (4,1,0) # removed

COMPAT_BGL = v >= (2,8,0) and v < (5,0,0) #bgl removed in favour of gpu

COMPAT_FCURVES = v >= (2,8,0) and v < (5,0,0) # 5.0 introduces fcurves and channelbags

COMPAT_SHADOW = v >= (2,8,0) and v < (4,2,0) # 4.2 got rid of this

# -----------------------------------------------------------------------------
#
