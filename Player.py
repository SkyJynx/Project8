from CollideObjectBase import SphereCollideObject

from panda3d.core import Loader, NodePath, Vec3, CollisionHandlerEvent
from direct.task.Task import TaskManager
from typing import Callable
from direct.task import Task

from direct.interval.LerpInterval import LerpFunc
from direct.particles.ParticleEffect import ParticleEffect
#Regex module import from string editing
import re
from classes import Missile

from hitpoints import hitPoints


class Ship(SphereCollideObject):
    def __init__(self, loader: Loader, taskMgr: TaskManager, accept: Callable[[str, Callable], None], modelPath: str, parentNode: NodePath, nodeName:str, texPath: str, posVec: Vec3, scaleVec: float, render: NodePath, traverser):
        super(Ship, self).__init__(loader, modelPath, parentNode, nodeName, Vec3(0.3, 0, 0), 2)

        self.accept = accept
        self.taskManager = taskMgr
        self.loader = loader
        self.render = render
        
        self.modelNode.setPos(posVec)
        self.modelNode.setScale(scaleVec)
        self.modelNode.setName(nodeName)

        tex = loader.loadTexture(texPath)
        self.modelNode.setTexture(tex, 1)

        self.scaleNote = scaleVec

        self.SetKeyBindings()

        self.reloadTime = 0.25
        self.missileDistance = 4000 #until the missile explodes
        self.missileBay = 3 # only one missile in the bay to be launched

        self.cntExplode = 0
        self.explodeIntervals = {}

        self.traverser = traverser
        self.handler = CollisionHandlerEvent()

        self.handler.addInPattern('into')
        self.accept('into', self.HandleInto)

        self.taskManager.add(self.CheckIntervals, 'checkMissiles', 34)


    def CheckIntervals(self, task):
        for i in Missile.Intervals:
            #isPlaying returns true or false to see if the missile has gotten to the end of its path
            if not Missile.Intervals[i].isPlaying():
                #if a missile's path is done, we get rid of everything to do with that missile
                Missile.cNodes[i].detachNode()
                Missile.fireModels[i].detachNode()
                del Missile.Intervals[i]
                del Missile.fireModels[i]
                del Missile.cNodes[i]
                del Missile.collisionSolids[i]
                print (i + ' has reached the end of its fire solution.')
                #we break because when things are deleted from a dictionary, we have to refactor the dictionary so we can resuse it. This is because when we delete things, there's a gap at that point.
                break
        return Task.cont

    def Fire(self):
        if self.missileBay:
            travRate = self.missileDistance
            aim = self.modelNode.parent.getRelativeVector(self.modelNode, Vec3.forward()) #the direction the ship is facing
            aim.normalize()
            fireSolution = aim * travRate
            inFront = aim * 100
            travVec = fireSolution + self.modelNode.getPos()
            self.missileBay -=1
            tag = 'Missile' + str(Missile.missileCount)
            posVec = self.modelNode.getPos() + inFront #spawn missile in front of ship's nose
            #create missile
            currentMissile = Missile(self.loader, './Assets/Phaser/phaser.egg', self.modelNode.parent, tag, posVec, 4.0)
            
            self.traverser.addCollider(currentMissile.collisionNode, self.handler)

            # "fluid = 1" makes collision be checked between the last interval and this interval to make sure there's nothing between both checks that wasn't hit
            Missile.Intervals[tag] = currentMissile.modelNode.posInterval(2.0, travVec, startPos = posVec, fluid = 1) #previous poblem
            Missile.Intervals[tag].start()
        else:
            #if we aren't reloading, we want to start reloading
            if not self.taskManager.hasTaskNamed('reload'):
                print('Initializing reload...')
                #call the reload method on no delay
                self.taskManager.doMethodLater(0, self.Reload, 'reload')
                return Task.cont
    
    def Reload(self, task):
        if task.time > self.reloadTime:
            self.missileBay += 3
            print("Reload complete.")
            return Task.done
        elif task.time <= self.reloadTime:
            print("Reload Proceeding...")
            return Task.cont
               
    def HandleInto(self, entry):
        fromNode = entry.getFromNodePath().getName()
        print ("fromNode: " + fromNode)
        intoNode = entry.getIntoNodePath().getName()
        print ("intoNode: " + intoNode)
        

        intoPosition = Vec3(entry.getSurfacePoint(self.render))

        tempVar = fromNode.split('_')
        print ("tempVar: " + str(tempVar))
        shooter = tempVar[0]
        print ("Shooter: " + str(shooter))
        tempVar = intoNode.split('-')
        print ("TempVar1: " + str(tempVar))
        tempVar = intoNode.split('_')
        print ("TempVar2: " + str(tempVar))
        victim = tempVar[0]
        print ("Victim: " + str(victim))

        pattern = r'[0-9]'
        strippedString = re.sub(pattern, '', victim)

        if strippedString == "Drone" or strippedString == "planet" or strippedString == "Station":
            print(strippedString)
            print (victim, 'hit at ', intoPosition)
            self.DestroyObject(victim, intoPosition)
        elif strippedString == "Queen":
            print(strippedString)
            print (victim, 'hit at ', intoPosition)
            hitPoints.queenHP = hitPoints.queenHP - 1
            print ('Queen HP: ', hitPoints.queenHP)
            if strippedString == "Queen" and hitPoints.queenHP == 0:
                self.DestroyObject(victim, intoPosition)
        print(shooter + ' is DONE.')
        Missile.Intervals[shooter].finish()
    
    def DestroyObject(self, hitID, hitPosition):
        nodeID = self.render.find(hitID)
        nodeID.detachNode()

        #start the explosion
        self.SetParticles()
        self.explodeNode.setPos(hitPosition)
        self.Explode()

    def Explode(self):
        self.cntExplode += 1
        tag = 'particles-' + str(self.cntExplode)

        self.explodeIntervals[tag] = LerpFunc(self.ExplodeLight, duration = 2.0)
        self.explodeIntervals[tag].start()
    
    def ExplodeLight(self, t):
        if t == 1.0 and self.explodeEffect:
            self.explodeEffect.disable()
        
        elif t == 0:
            self.explodeEffect.start(self.explodeNode)

    def SetParticles(self):
        base.enableParticles()
        self.explodeEffect = ParticleEffect()
        self.explodeEffect.loadConfig("./Assets/Part-Efx/Petesexplode.ptf")
        self.explodeEffect.setScale(30)
        self.explodeNode = self.render.attachNewNode('ExplosionEffects')


    def SetKeyBindings(self): #all key bindings for spaceship movement
        #forward movement
        self.accept('space', self.GoForward, [1])
        self.accept('space-up', self.GoForward, [0])
        #left turn
        self.accept('a', self.GoLeft, [1])
        self.accept('a-up', self.GoLeft, [0])
        #right turn
        self.accept('d', self.GoRight, [1])
        self.accept('d-up', self.GoRight, [0])
        #down turn
        self.accept('s', self.GoUp, [1])
        self.accept('s-up', self.GoUp, [0])
        #down turn
        self.accept('w', self.GoDown, [1])
        self.accept('w-up', self.GoDown, [0])
        #left roll
        self.accept('q', self.RollLeft, [1])
        self.accept('q-up', self.RollLeft, [0])
        #right roll
        self.accept('e', self.RollRight, [1])
        self.accept('e-up', self.RollRight, [0])
        
        #speed boost - this is to make testing faster.
        self.accept('v', self.GoFaster, [1])
        self.accept('v-up', self.GoFaster, [0])

        #back up - this is to make testing faster.
        self.accept('z', self.GoBack, [1])
        self.accept('z-up', self.GoBack, [0])

        #fire missile
        self.accept('f', self.Fire)

    #FORWARD
    def GoForward(self, keyDown):
        if keyDown:
            self.taskManager.add(self.MoveForward, 'MoveForward')
        else:
            self.taskManager.remove('MoveForward')
    def MoveForward(self, task):
        rate = 5
        trajectory = self.modelNode.parent.getRelativeVector(self.modelNode, Vec3.forward())
        trajectory.normalize()
        self.modelNode.setFluidPos(self.modelNode.getPos() + trajectory * rate)
        return Task.cont

    #LEFT
    def GoLeft(self, keyDown):
        if keyDown:
            self.taskManager.add(self.TurnLeft, 'TurnLeft')
        else:
            self.taskManager.remove('TurnLeft')
    def TurnLeft(self, task):
        #half a degree every frame.
        rate = 0.5
        self.modelNode.setH(self.modelNode.getH() + rate)
        return Task.cont

    #RIGHT
    def GoRight(self, keyDown):
        if keyDown:
            self.taskManager.add(self.TurnRight, 'TurnRight')
        else:
            self.taskManager.remove('TurnRight')
    def TurnRight(self, task):
        #half a degree every frame.
        rate = -0.5
        self.modelNode.setH(self.modelNode.getH() + rate)
        return Task.cont

    #UP
    def GoUp(self, keyDown):
        if keyDown:
            self.taskManager.add(self.TurnUp, 'TurnUp')
        else:
            self.taskManager.remove('TurnUp')
    def TurnUp(self, task):
        #half a degree every frame.
        rate = -0.5
        self.modelNode.setP(self.modelNode.getP() + rate)
        return Task.cont

    #DOWN
    def GoDown(self, keyDown):
        if keyDown:
            self.taskManager.add(self.TurnDown, 'TurnDown')
        else:
            self.taskManager.remove('TurnDown')
    def TurnDown(self, task):
        #half a degree every frame.
        rate = 0.5
        self.modelNode.setP(self.modelNode.getP() + rate)
        return Task.cont

    #LEFTROLL
    def RollLeft(self, keyDown):
        if keyDown:
            self.taskManager.add(self.LeftRoll, 'LeftRoll')
        else:
            self.taskManager.remove('LeftRoll')
    def LeftRoll(self, task):
        #half a degree every frame.
        rate = -0.5
        self.modelNode.setR(self.modelNode.getR() + rate)
        return Task.cont

    #RIGHTROLL
    def RollRight(self, keyDown):
        if keyDown:
            self.taskManager.add(self.RightRoll, 'RightRoll')
        else:
            self.taskManager.remove('RightRoll')
    def RightRoll(self, task):
        #half a degree every frame.
        rate = 0.5
        self.modelNode.setR(self.modelNode.getR() + rate)
        return Task.cont
    
    #TEST SPEED
    def GoFaster(self, keyDown):
        if keyDown:
            self.taskManager.add(self.MoveFaster, 'MoveFaster')
        else:
            self.taskManager.remove('MoveFaster')
    def MoveFaster(self, task):
        rate = 20
        trajectory = self.modelNode.parent.getRelativeVector(self.modelNode, Vec3.forward())
        trajectory.normalize()
        self.modelNode.setFluidPos(self.modelNode.getPos() + trajectory * rate)
        return Task.cont

    #REVERSE
    def GoBack(self, keyDown):
        if keyDown:
            self.taskManager.add(self.MoveBack, 'MoveBack')
        else:
            self.taskManager.remove('MoveBack')
    def MoveBack(self, task):
        rate = -5
        trajectory = self.modelNode.parent.getRelativeVector(self.modelNode, Vec3.forward())
        trajectory.normalize()
        self.modelNode.setFluidPos(self.modelNode.getPos() + trajectory * rate)
        return Task.cont