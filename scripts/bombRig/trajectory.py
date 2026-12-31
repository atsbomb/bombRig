# bombRig
# Trajectory Edit
# select as many objects you want.

import maya.cmds as cmds
import bombRig.lib as lib

def isTranslationLocked(target):
    if cmds.getAttr(target + '.tx', l=1): return 1
    if cmds.getAttr(target + '.ty', l=1): return 1
    if cmds.getAttr(target + '.tz', l=1): return 1
    return 0

def isRotationLocked(target):
    if cmds.getAttr(target + '.rx', l=1): return 1
    if cmds.getAttr(target + '.ry', l=1): return 1
    if cmds.getAttr(target + '.rz', l=1): return 1
    return 0

def applyPointConstraint(source, target):
    if isTranslationLocked(target):
        cmds.warning(f'Translation of {target} is locked. Skipping to apply pointConstraint.')
    else:
        cmds.pointConstraint(source, target, mo=0)
        print(f'Applied pointConstraint {source} -> {target}')

def applyOrientConstraint(source, target):
    if isRotationLocked(target):
        cmds.warning(f'Rotation of {target} is locked. Skipping to apply orientConstraint.')
    else:
        cmds.orientConstraint(source, target, mo=0)
        print(f'Applied orientConstraint {source} -> {target}')

def bake(targets, keepUnbakedKeys=1):
    cmds.refresh(suspend=1)
    cmds.bakeResults(targets, time=tuple([cmds.playbackOptions(q=1, min=1), cmds.playbackOptions(q=1, max=1)]), sb=1, sm=0, pok=keepUnbakedKeys)
    cmds.filterCurve(targets)
    cmds.refresh(suspend=0)

def attachTranslationOnly(sources, targets):
    for objs in zip(sources, targets):
        applyPointConstraint(objs[0], objs[1])

def run():

    sels = cmds.ls(sl=1)
    curTime = cmds.currentTime(q=1)
    activeRange = [cmds.playbackOptions(q=1, min=1), cmds.playbackOptions(q=1, max=1)]

    locs = []
    for sel in sels:
        loc = lib.generateLocator(name=sel + '_pathAnim_loc')
        locRot = lib.generateLocator(name=sel + '_pathAnimRot_loc')
        cmds.parent(locRot, loc)
        locs.append(loc)
        cmds.setAttr(locRot + '.ro', cmds.getAttr(sel + '.ro') )

        points = []

        applyOrientConstraint(sel, locRot)
        bake(locRot)
        cmds.delete(locRot, constraints=1)
        applyOrientConstraint(locRot, sel)

        for t in range(int(activeRange[0]), int(activeRange[1]) + 1):
            cmds.currentTime(t)
            points.append(cmds.xform(sel, ws=1, q=1, t=1))

        cmds.currentTime(curTime)

        curve = cmds.curve(d=1, p=points)

        pathAnim = cmds.pathAnimation(loc, curve, follow=0, fractionMode=0, startTimeU=activeRange[0], endTimeU=activeRange[1])
        cmds.cutKey(pathAnim + '.uValue')

        for i in range(int(activeRange[0]), int(activeRange[1]) +1):
            cmds.setKeyframe(pathAnim + '.uValue', v=i-int(activeRange[0]), t=i)

    attachTranslationOnly(locs, sels)
