import maya.cmds as cmds
import bombRig.lib as lib

ue5man = [['pelvis', 'pelvis'],
          ['spine_04', 'spine_04'],
          ['head', 'head'],
          ['upperarm_l', 'lowerarm_l'],
          ['lowerarm_l', 'hand_l'],
          ['hand_l', 'middle_01_l'],
          ['upperarm_r', 'lowerarm_r'],
          ['lowerarm_r', 'hand_r'],
          ['hand_r', 'middle_01_r'],
          ['thigh_l', 'calf_l'],
          ['calf_l', 'foot_l'],
          ['foot_l', 'ball_l'],
          ['thigh_r', 'calf_r'],
          ['calf_r', 'foot_r'],
          ['foot_r', 'ball_r']]


def findMatchedItemInList(findItem, targetList):
    matchedItem = ''
    
    for targetItem in targetList:
        if findItem == targetItem.split(':')[-1]:
            print(f'found {findItem} in {targetItem}.')
            matchedItem = targetItem

    return matchedItem

def run():

    generatedLocs = []
    
    if not cmds.ls(sl=1):
        print('Please select the root node that contains template skeletons in the hierarchy.')
        return 0

    sel = cmds.ls(sl=1)[0]
    allJoints = cmds.listRelatives(sel, allDescendents=1, type='joint')
    
    for jnt in ue5man:
    
        firstJoint = findMatchedItemInList(jnt[0], allJoints)
        secondJoint = findMatchedItemInList(jnt[1], allJoints)
        
        if cmds.objExists(firstJoint) and cmds.objExists(secondJoint):
    
            loc = lib.generateLocator(name=f'{firstJoint}_loc')
            generatedLocs.append(loc)
            cmds.hide(loc)
            cmds.pointConstraint(firstJoint, secondJoint, loc)
    
    #locCom = lib.generateLocator(name='com')
    #generatedLocs.append(locCom)
    ballCom = cmds.polyPrimitive(n='com')[0]
    generatedLocs.append(ballCom)
    shape = cmds.listRelatives(ballCom, s=1)[0]
    cmds.setAttr(f'{shape}.overrideEnabled', 1)
    cmds.setAttr(f'{shape}.overrideColor', 14)

    for jnt in ue5man:
        if jnt[0] == 'pelvis': w = 25
        if jnt[0] == 'spine_04': w = 33
        if jnt[0] == 'head': w = 12.5
        if jnt[0] == 'upperarm_l': w = 9
        if jnt[0] == 'lowerarm_l': w = 5
        if jnt[0] == 'hand_l': w = 2
        if jnt[0] == 'upperarm_r': w = 9
        if jnt[0] == 'lowerarm_r': w = 5
        if jnt[0] == 'hand_r': w = 2
        if jnt[0] == 'thigh_l': w = 15
        if jnt[0] == 'calf_l': w = 7
        if jnt[0] == 'foot_l': w = 3
        if jnt[0] == 'thigh_r': w = 15
        if jnt[0] == 'calf_r': w = 7
        if jnt[0] == 'foot_r': w = 3
        
        #cmds.pointConstraint(findMatchedItemInList(jnt[0], allJoints), locCom, weight=w)
        cmds.pointConstraint(findMatchedItemInList(jnt[0], allJoints), ballCom, weight=w)
    
    cmds.group(generatedLocs, n='comGroup')
    #cmds.select(locCom)
    cmds.select(ballCom)
    
