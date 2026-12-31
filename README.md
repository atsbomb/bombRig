# bombRig

Functions to create a temporary rig for hierarchical skeleton (or similar sorts), while retaining the existing animation on the source object.

# Installation

Clone this repository and add the path to  `MAYA_MODULE_PATH` in your `Maya.env`. Create a shelf button for one off use or write some snippets of codes with predetermined selection if you are dealing with same structured skeleton multiple times i.e. UE mannequin or the provided rig that you don't like.

# Locator Scale

If you so choose to, local scale of locator can be controlled by the optionVar 'bombLocatorScale'.
```
import maya.cmds as cmds
cmds.optionVar(intValue=('bombLocatorScale', 30))
```

# Functions

## Rig generators

- FK

Select multiple objects in order and run. Everything selected will be driven by FK CON both translation and rotation where applicable.
```
import importlib
import bombRig.fk
importlib.reload(bombRig.fk)
bombRig.fk.run()
```

- IK

Select exactly 3 objects and run, IK chain top, middle and end in order.

```
import importlib
import bombRig.ik
importlib.reload(bombRig.ik)
bombRig.ik.run()
```

- Spine

Select more than 3 objects in order and run. First is considered hip, the last is considered chest, while the rest is spine. Creates 2 points pseudo spline IK set up. Tweak the blend value of orientConstraint for the middle joints to achieve the preferred bend ratio for the spine.

Note: this function is destructive. Original animation won't be kept exactly the same, though the function tries to retain best it can.
```
import importlib
import bombRig.spine
importlib.reload(bombRig.spine)
bombRig.spine.run()
```

- Aim FK

Select multiple objects and run. Rotation of selection(s) will be driven by 2 locators for aim and up vector.  

```
import importlib
import bombRig.aimFk
importlib.reload(bombRig.aimFk)
bombRig.aimFk.run()
```

- Trajectory

Select object(s) and run. Each selection will get the locator that runs on the curve, in which you can edit its CVs to alter the animation timing as each CV represents the position of the locator in time.

```
import importlib
import bombRig.trajectory
importlib.reload(bombRig.trajectory)
bombRig.trajectory.run()
```

## Module management

- Delete Module

Select any part of bombRig module and run. Function will ask if user wants to bake the original source object before deleting the module, or simply to delete the module.

```
import bombRig.deleteModule
import importlib
importlib.reload(bombRig.deleteModule)
bombRig.deleteModule.run()
```

## Helper generators

- Center of Mass

Select root node that contains skeleton in its hierarchy then run. The function creates a ball object that indicates the Center of Mass based on the predetermined body parts mass ratio.

Note: currently it only works with UE5MAN.
```
import importlib
import bombRig.com
importlib.reload(bombRig.com)
bombRig.com.run()
```
