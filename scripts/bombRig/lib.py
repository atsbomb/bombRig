import maya.cmds as cmds
from math import sqrt

def colorObject(color):

    if color == 'blue':
        colorOutliner = [0.264, 0.623, 1]
        colorViewport = [0.053, 0.352, 1]
    elif color == 'orange':
        colorOutliner = [1, 0.476, 0.188]
        colorViewport = [1, 0.195, 0.025]
    elif color == 'green':
        colorOutliner = [0.523, 1, 0.283]
        colorViewport = [0.240, 1, 0.062]
    elif color == 'pink':
        colorOutliner = [1, 0.440, 0.701]
        colorViewport = [1, 0.164, 0.456]
    else:
        colorOutliner = [1, 1, 1]
        colorViewport = [1, 1, 1]

    sels = cmds.ls(sl=1)

    for sel in sels:
        cmds.setAttr(f'{sel}.useOutlinerColor', 1)
        cmds.setAttr(f'{sel}.outlinerColor', colorOutliner[0], colorOutliner[1], colorOutliner[2])
        cmds.setAttr(sel + ".overrideEnabled", 1)
        cmds.setAttr(f'{sel}.overrideRGBColors', 1)
        cmds.setAttr(sel + ".overrideColorRGB", colorViewport[0], colorViewport[1], colorViewport[2])

def tagGroupNode(node, source, driver):
    
    # tag bombRig module identifier
    cmds.addAttr(f'{node}', ln='bombRig', dt='string')
    cmds.setAttr(f'{node}.bombRig', 'bombRig', type='string')
    
    # tag source and driver
    cmds.addAttr(f'{node}', ln='source', dt='string')
    cmds.setAttr(f'{node}.source', ','.join(source), type='string')
    cmds.addAttr(f'{node}', ln='driver', dt='string')
    cmds.setAttr(f'{node}.driver', ','.join(driver), type='string')

def findGroupNode(object):
    bombRigModule = ''
    found = 0
    tempParent = object

    # checking 50 parents should suffice most cases. recursive loop is overkill.
    for i in range(50):
        if cmds.objExists(f'{tempParent}.bombRig'):
            if cmds.getAttr(f'{tempParent}.bombRig') == 'bombRig':
                bombRigModule = tempParent
                found = 1
                break
        if cmds.listRelatives(tempParent, p=1):
            tempParent = cmds.listRelatives(tempParent, p=1)[0]
        else:
            tempParent = tempParent

    if found:
        return tempParent
    else:
        return 0

def getDistanceBetween(objA, objB):
    posA = cmds.xform(objA, q=1, t=1, ws=1)
    posB = cmds.xform(objB, q=1, t=1, ws=1)
    distance = sqrt((posA[0] - posB[0])**2 + (posA[1] - posB[1])**2 + (posA[2] - posB[2])**2)
    return distance

def generateLocator(name=''):
    """ Actual locator generation.Adding meta data for later use. """
    if name == '':
        loc = cmds.spaceLocator()[0]
    else:
        loc = cmds.spaceLocator(n=name)[0]

    # if optionVar for locator scale was present, set local scale
    if cmds.optionVar(exists='bombLocatorScale'):
        locShape = cmds.listRelatives(loc, s=1)[0]
        scaleValue = cmds.optionVar(q='bombLocatorScale')
        cmds.setAttr(f'{locShape}.localScaleX', scaleValue)
        cmds.setAttr(f'{locShape}.localScaleY', scaleValue)
        cmds.setAttr(f'{locShape}.localScaleZ', scaleValue)

    return loc

