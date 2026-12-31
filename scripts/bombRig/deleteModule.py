# Delete bombRig module
# It only works for 1 module only, it will be the first selection that gets deleted
# Reason for above being that there might be a case where user have some bombRig or something else stacked in complicated nested hierarchy

import maya.cmds as cmds
import bombRig.lib as lib

def run():
    sels = cmds.ls(sl=1)
    parent = ''

    if sels:
        parent = lib.findGroupNode(sels[0])

    if parent:
        sourceObjs = cmds.getAttr(f'{parent}.source')
        driverObjs = cmds.getAttr(f'{parent}.driver')
        sources = sourceObjs.split(',')
        drivers = driverObjs.split(',')

        # Bake and Delete
        cmds.bakeResults(sources, time=(cmds.playbackOptions(q=1, min=1), cmds.playbackOptions(q=1, max=1)), sb=1, sm=0, pok=1)
        cmds.delete(drivers, constraints=1)
        cmds.delete(parent)

    else:
        cmds.warning('No bombRig module found based on the current selection.')
