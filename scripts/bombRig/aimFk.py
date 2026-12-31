# bombRig simpler
# aim FK - Modified for 3 selection input
# Select 3 objects in order:
# 1. Aim target (determines aim direction)
# 2. Up target (determines up vector)
# 3. Driven object (the object that will be controlled by the aim constraint)

import maya.cmds as cmds
import bombRig.lib as lib

def run():
    sels = cmds.ls(sl=1)
    
    # Check if exactly 3 objects are selected
    if len(sels) != 3:
        cmds.warning("Please select exactly 3 objects in order: [aim target], [up target], [driven object]")
        return

    aimTarget = sels[0]    # First selection - determines aim direction
    upTarget = sels[1]     # Second selection - determines up vector
    drivenObject = sels[2] # Third selection - object to be driven

    # Create the main locator that will drive the driven object
    mainLoc = lib.generateLocator(name=f'{drivenObject}_aimFk_loc')
    
    # Position and orient the main locator to match the driven object
    cmds.xform(mainLoc, ws=1, t=cmds.xform(drivenObject, q=1, ws=1, t=1), ro=cmds.xform(drivenObject, q=1, ws=1, ro=1))
    
    # Create point constraint to keep the locator positioned with the driven object
    cmds.pointConstraint(drivenObject, mainLoc)
    
    # Create the aim constraint on the main locator
    # The locator will aim at the aimTarget and use upTarget for the up vector
    aimConstraintNode = cmds.aimConstraint(
        aimTarget, mainLoc,
        aim=[1, 0, 0],        # Default aim along X-axis
        u=[0, 1, 0],          # Default up along Y-axis
        wut='object',         # World up type is object
        wuo=upTarget,         # World up object is our up target
        mo=1
    )
    
    # Create the group for organization
    group = cmds.group(mainLoc, n=f'{drivenObject}_aimFk_loc_grp')
    
    # Create the orient constraint to drive the original object
    cmds.orientConstraint(mainLoc, drivenObject, mo=0)
    
    # Color the locator
    cmds.select(mainLoc)
    lib.colorObject('pink')
    
    # Tag the group node (assuming this function exists in your lib)
    lib.tagGroupNode(group, [drivenObject], [mainLoc])
    
    # Select the main locator for easy access
    cmds.select(mainLoc)