# bombRig simpler
# IK chain 3 joints
# Select exactly 3 objects: IK start joint, IK mid joint and IK end joint
# Generated IK chain will be parentConstrained to source's parent object

import maya.cmds as cmds
import bombRig.lib as lib

def run():

    sels = cmds.ls(sl=1)

    # base joint chain
    cmds.select(cl=1)
    sj = cmds.joint(n=f'{sels[0]}_ik_jnt')
    cmds.matchTransform(sj, sels[0], position=1, rotation=1)
    cmds.makeIdentity(sj, apply=1, translate=1, rotate=1, scale=1)
    cmds.select(sj)
    mj = cmds.joint(n=f'{sels[1]}_ik_jnt')
    cmds.matchTransform(mj, sels[1], position=1, rotation=1)
    cmds.makeIdentity(mj, apply=1, translate=1, rotate=1, scale=1)
    cmds.select(mj)
    ej = cmds.joint(n=f'{sels[2]}_ik_jnt')
    cmds.matchTransform(ej, sels[2], position=1, rotation=1)
    cmds.makeIdentity(ej, apply=1, translate=1, rotate=1, scale=1)

    # ik chain middle point loc
    distanceUpMid = lib.getDistanceBetween(sj, mj)
    distanceMidEnd = lib.getDistanceBetween(mj, ej)

    chainMidLoc = lib.generateLocator(name=f'{sels[0]}_chainMiddle_loc')
    cmds.pointConstraint(sj, chainMidLoc, w=distanceMidEnd)
    cmds.pointConstraint(ej, chainMidLoc, w=distanceUpMid)
    cmds.aimConstraint(sels[1], chainMidLoc, aim=[1,0,0], u=[0,1,0], wut='object', wuo=ej)
    
    # pole ref loc
    poleRefLoc = lib.generateLocator(name=f'{sels[0]}_poleRef_loc')
    cmds.parent(poleRefLoc, chainMidLoc)

    # ik setup
    sjl = lib.generateLocator(name=f'{sels[0]}_ik_loc')
    group = cmds.group(sjl, n=f'{sels[0]}_root_ik_grp')
    cmds.pointConstraint(sels[0], group, mo=0)
    cmds.delete(cmds.pointConstraint(sj, sjl, mo=0))
    cmds.pointConstraint(sjl, sj, mo=0)

    ikh, ee = cmds.ikHandle(sj=sj, ee=ej)

    ikhl = lib.generateLocator(name=f'{sels[2]}_ik_loc')
    cmds.pointConstraint(ikhl, ikh)
    polel = lib.generateLocator(name=f'{sels[1]}_pole_loc')
    cmds.poleVectorConstraint(polel, ikh)

    mainGroup = cmds.group(group, sj, ikh, ikhl, polel, n=f'{sels[2]}_ik_loc_grp')

    # match ikHandle to end joint
    for t in range(int(cmds.playbackOptions(q=1, min=1)), int(cmds.playbackOptions(q=1, max=1)) + 1):
        cmds.currentTime(t)
        cmds.xform(ikhl, ws=1, t=cmds.xform(sels[2], q=1, ws=1, t=1), ro=cmds.xform(sels[2], q=1, ws=1, ro=1))
        cmds.setKeyframe(ikhl)

    # match pole to mid joint with offset
    for t in range(int(cmds.playbackOptions(q=1, min=1)), int(cmds.playbackOptions(q=1, max=1)) + 1):
        cmds.currentTime(t)
        cmds.setAttr(f'{poleRefLoc}.t', 0, 0, 0)
        cmds.xform(poleRefLoc, ws=1, t=cmds.xform(sels[1], q=1, ws=1, t=1), ro=cmds.xform(sels[1], q=1, ws=1, ro=1))
        cmds.setAttr(f'{poleRefLoc}.t', distanceUpMid + distanceMidEnd, 0, 0)
        cmds.xform(polel, ws=1, t=cmds.xform(poleRefLoc, q=1, ws=1, t=1), ro=cmds.xform(poleRefLoc, q=1, ws=1, ro=1))
        cmds.setKeyframe(polel)

    cmds.currentTime(int(cmds.playbackOptions(q=1, min=1)))

    for p in zip([sj, mj], [sels[0], sels[1]]):
        skipRot = []
        if cmds.getAttr(p[1] + '.rx', l=1):
            skipRot.append('x')
        if cmds.getAttr(p[1] + '.ry', l=1):
            skipRot.append('y')
        if cmds.getAttr(p[1] + '.rz', l=1):
            skipRot.append('z')

        cmds.parentConstraint(p[0], p[1], st=['x', 'y', 'z'], sr=skipRot, mo=0)

    cmds.orientConstraint(ikhl, sels[2], mo=1)

    cmds.hide([sj, ikh, group])

    cmds.delete([ikhl, polel], staticChannels=1)
    cmds.filterCurve([ikhl, polel])

    cmds.delete(chainMidLoc)

    cmds.select(mainGroup, hi=1)
    lib.colorObject('blue')

    lib.tagGroupNode(mainGroup, sels, [sj, mj, ikhl])

    cmds.select([ikhl, polel])

