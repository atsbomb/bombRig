# 2 point spine IK
# first be hip, last be chest

import maya.cmds as cmds
import bombRig.lib as lib

def run():
    sels = cmds.ls(sl=1)
    origSels = cmds.ls(sl=1)
    hipJoint = sels.pop(0)
    chestJoint = sels.pop(-1)

    hipLoc = lib.generateLocator(name=f'{hipJoint}_spine_loc')
    chestLoc = lib.generateLocator(name=f'{chestJoint}_spine_loc')

    midLocs = []
    for j in sels:
        loc = lib.generateLocator(name=f'{j}_spine_loc')
        midLocs.append(loc)
        cmds.pointConstraint(j, loc, mo=0)
        cmds.hide(loc)

    # grouping
    group = cmds.group([hipLoc, chestLoc, *midLocs], n=f'{hipJoint}_spine_loc_grp')
    if not cmds.listRelatives(hipJoint, p=1):
        # no parent
        pass
    else:
        # parent exists
        parent = cmds.listRelatives(hipJoint, p=1)
        cmds.parentConstraint(parent, group)


    for p in zip([hipJoint, chestJoint], [hipLoc, chestLoc]):
        for t in range(int(cmds.playbackOptions(q=1, min=1)), int(cmds.playbackOptions(q=1, max=1)) + 1):
            cmds.currentTime(t)
            cmds.xform(p[1], ws=1, t=cmds.xform(p[0], q=1, ws=1, rp=1), ro=cmds.xform(p[0], q=1, ws=1, ro=1))
            cmds.setKeyframe(p[1])

    cmds.cutKey(f'{chestLoc}.t')
    cmds.pointConstraint(chestJoint, chestLoc, mo=0)

    for l in midLocs:
        cmds.orientConstraint(hipLoc, chestLoc, l, mo=0)

    # attach loc xform to source
    cmds.pointConstraint(hipLoc, hipJoint)
    cmds.orientConstraint(hipLoc, hipJoint)

    for p in zip(midLocs, sels):
        cmds.orientConstraint(p[0], p[1], mo=1)

    cmds.orientConstraint(chestLoc, chestJoint)

    cmds.delete([hipLoc, chestLoc], staticChannels=1)
    cmds.filterCurve([hipLoc, chestLoc])

    cmds.select(group, hi=1)
    lib.colorObject('green')

    lib.tagGroupNode(group, origSels, [hipLoc, chestLoc, *midLocs])

    cmds.select(hipLoc, chestLoc)