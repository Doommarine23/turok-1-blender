# turok-1-blender
This is a fork of Behemoth Programmer's Turok 1 Blender Tools.

Behemoth's original tools are free to download but do not have a public github page to fork from. 

I have received written permission to work on my fork.

The initial upload of this git depot repository is derived from the latest at time of writing: V 1.3.1

Major changes will be summarized here once they are completed.

# Major Changes

## BUG FIXES:
Previewing sounds now has a null check and will no longer eventually fail.

## COMPATIBILITY:
Now compatible with Blender versions 2.83.9 through 4.6.17 LTS.

I have not tested every single sub-version. Let me know if you get any errors.

It is only partially compatible with 5.0.0+. Import/Export of static meshes is fine. I need to figure out the animation fcurves for skeletal meshes and animations.

This is achieved by running version checks and running specific API functions for specific Blender versions. I will attempt to keep it up to date with future versions as the API changes.

The core plugin and features, e.g. import/export models, anims and map imports, should always stay compatible with old versions of Blender.
But in the future, new features may be incompatible with new Blender versions.

# Future Plans

Backporting certain features from T2 and T3 editor such as chrome/spheremap materials being visible

# Pie in the Sky

Finishing the map exporter. I have no idea where to begin with this, but I want to do it.

# License
GNU V2 to comply with BP's original license as indicated in various source files.
