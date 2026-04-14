from direct.showbase.ShowBase import ShowBase
from panda3d.core import * 
from direct.task import Task

from direct.task.Task import TaskManager
import defensepaths as defensePath

from CollideObjectBase import *

from direct.gui.OnscreenImage import OnscreenImage

from direct.interval.IntervalGlobal import Sequence


class Universe(InverseSphereCollideObject):
    def __init__(self, loader: Loader, modelPath: str, parentNode: NodePath, nodeName:str, texPath: str, posVec: Vec3, scaleVec: float):
        super(Universe, self).__init__(loader, modelPath, parentNode, nodeName, Vec3(0, 0, 0), 0.9)
        self.modelNode.setPos(posVec)
        self.modelNode.setScale(scaleVec)
        self.modelNode.setName(nodeName)

        tex = loader.loadTexture(texPath)
        self.modelNode.setTexture(tex, 1)

        self.scaleNote = scaleVec

class Planet(SphereCollideObject):
    def __init__(self, loader: Loader, modelPath: str, parentNode: NodePath, nodeName:str, texPath: str, posVec: Vec3, scaleVec: float):
        super(Planet, self).__init__(loader, modelPath, parentNode, nodeName, Vec3(0, 0, 0), 1.1)
        self.modelNode.setPos(posVec)
        self.modelNode.setScale(scaleVec)
        self.modelNode.setName(nodeName)

        tex = loader.loadTexture(texPath)
        self.modelNode.setTexture(tex, 1)

        self.scaleNote = scaleVec

class Station(CapsuleCollidableObject):
    def __init__(self, loader: Loader, modelPath: str, parentNode: NodePath, nodeName:str, texPath: str, posVec: Vec3, scaleVec: float):
        super(Station, self).__init__(loader, modelPath, parentNode, nodeName, 1, -1, 9, 1, -1, -9, 9)
        self.modelNode.setPos(posVec)
        self.modelNode.setScale(scaleVec)
        self.modelNode.setName(nodeName)

        tex = loader.loadTexture(texPath)
        self.modelNode.setTexture(tex, 1)

        self.scaleNote = scaleVec

class Missile(SphereCollideObject):
    fireModels = {}
    cNodes = {}
    collisionSolids = {}
    Intervals = {}
    missileCount = 0

    def __init__(self, loader: Loader, modelPath: str, parentNode: NodePath, nodeName: str, posVec: Vec3, scaleVec: float = 1.0):
        super(Missile, self).__init__(loader, modelPath, parentNode, nodeName, Vec3(0,0,0), 3.0)
        self.modelNode.setScale(scaleVec)
        self.modelNode.setPos(posVec)

        Missile.missileCount += 1
        Missile.fireModels[nodeName] = self.modelNode
        Missile.cNodes[nodeName] = self.collisionNode
        #retrieve solid for collision node
        Missile.collisionSolids[nodeName] = self.collisionNode.node().getSolid(0)
        Missile.cNodes[nodeName].show()

        print("Fire Missile #" + str(Missile.missileCount))

#CAMERA
def SetCamera(self):
    self.disableMouse()
    self.camera.reparentTo(self.Ship.modelNode)
    self.camera.setFluidPos(0.1, -9.5, 2)


def EnableHUD(self):
    self.Hud = OnscreenImage(image = "./Assets/Hud/ReticleIV.png", pos = Vec3(0, 0, 0), scale = 0.15)
    self.Hud.setTransparency(TransparencyAttrib.MAlpha)

class ColorDrone(SphereCollideObject):
    droneCount = 0
    def __init__(self, loader: Loader, modelPath: str, parentNode: NodePath, nodeName:str, texPath: str, posVec: Vec3, scaleVec: float, r = 0.6, g = 0.6, b = 1.0, a = 1.0):
        super(ColorDrone, self).__init__(loader, modelPath, parentNode, nodeName, Vec3(0, 0, 0), 1)
        self.modelNode.setPos(posVec)
        self.modelNode.setScale(scaleVec)
        self.modelNode.setName(nodeName)

        tex = loader.loadTexture(texPath)
        self.modelNode.setTexture(tex, 1)

        self.scaleNote = scaleVec
        
        self.modelNode.setColorScale(r, g, b, a)

class Orbiter(SphereCollideObject):
    def __init__(self, loader: Loader, taskMgr: TaskManager, modelPath: str, parentNode: NodePath, nodeName: str, scaleVec: Vec3, texPath: str, centralObject: PlacedObject, orbitRadius: float, orbitType: str, staringAt: Vec3):
        super(Orbiter, self,).__init__(loader, modelPath, parentNode, nodeName, Vec3(0, 0, 0), 3.2)

        
        Orbiter.numOrbits = 0
        Orbiter.velocity = 0.005
        Orbiter.cloudTimer = 240

        self.taskMgr = taskMgr
        self.orbitType = orbitType
        self.modelNode.setScale(scaleVec)
        tex = loader.loadTexture(texPath)
        self.modelNode.setTexture(tex, 1)
        self.orbitObject = centralObject
        self.orbitRadius = orbitRadius
        self.staringAt = staringAt
        Orbiter.numOrbits += 1


        self.cloudClock = 0

        self.taskFlag = "Traveler-" + str(Orbiter.numOrbits)
        taskMgr.add(self.Orbit, self.taskFlag)

    def Orbit(self, task):
        if self.orbitType == "MLB":
            positionVec = defensePath.BaseballSeams(task.time * Orbiter.velocity, self.numOrbits, 2.0)
            self.modelNode.setPos(positionVec * self.orbitRadius + self.orbitObject.modelNode.getPos())

        elif self.orbitType == "Cloud":
            if self.cloudClock < Orbiter.cloudTimer:
                self.cloudClock += 1
                
            else: 
                self.cloudClock = 0
                positionVec = defensePath.Cloud()
                self.modelNode.setPos(positionVec * self.orbitRadius + self.orbitObject.modelNode.getPos())
        self.modelNode.lookAt(self.staringAt.modelNode)
        return task.cont
    
class Wanderer(SphereCollideObject):
    numWanderers = 0

    def __init__(self, loader: Loader, modelPath: str, parentNode: NodePath, modelName: str, scaleVec: Vec3, texPath: str, staringAt: Vec3, route: int):
        super(Wanderer, self).__init__(loader, modelPath, parentNode, modelName, Vec3(0,0,0), 3.2)

        self.modelNode.setScale(scaleVec)
        tex = loader.loadTexture(texPath)
        self.modelNode.setTexture(tex, 1)
        self.staringAt = staringAt
        Wanderer.numWanderers += 1

        posInterval0 = self.modelNode.posInterval(20, Vec3(300, 6000, 500), startPos = Vec3(-40, -20, 10))
        posInterval1 = self.modelNode.posInterval(20, Vec3(700, -2000, 100), Vec3(300, 6000, 500))
        posInterval2 = self.modelNode.posInterval(20, Vec3(-40, -20, 10), startPos = Vec3(700, -2000, 100))
        
        posInterval3 = self.modelNode.posInterval(20, Vec3(0, -900, -1000), startPos = Vec3(700, -200, 100))
        posInterval4 = self.modelNode.posInterval(20, Vec3(700, -200, 100), startPos = Vec3(0, -900, -1000))


        route1 = Sequence(posInterval0, posInterval1, posInterval2, name = "Traveler1")

        route2 = Sequence(posInterval3, posInterval4, name = "Traveler2")
        if route == 1:
            self.travelRoute = route1
        elif route == 2:
            self.travelRoute = route2

        self.travelRoute.loop()
    
class Queen(SphereCollideObject):
    numQueens = 0

    def __init__(self, loader: Loader, modelPath: str, parentNode: NodePath, modelName: str, scaleVec: Vec3, texPath: str, staringAt: Vec3, route: int):
        super(Queen, self).__init__(loader, modelPath, parentNode, modelName, Vec3(0,0,0), 6.2)

        self.modelNode.setScale(scaleVec)
        tex = loader.loadTexture(texPath)
        self.modelNode.setTexture(tex, 1)
        
        self.modelNode.setColorScale(-100, -100, -100, 1.0)

        self.staringAt = staringAt
        Queen.numQueens += 1

#    posInterval = self.modelNode.posInterval(20, Vec3(ENDPOINT), startPos = Vec3(STARTPOINT))

        posInterval1 = self.modelNode.posInterval(10, Vec3(-500, 500, 250), startPos = Vec3(500, 500, 250))
        posInterval2 = self.modelNode.posInterval(10, Vec3(-500, -500, 250), Vec3(-500, 500, 250))
        posInterval3 = self.modelNode.posInterval(10, Vec3(500, 500, 250), startPos = Vec3(-500, -500, 250))


        route1 = Sequence(posInterval1, posInterval2, posInterval3, name = "Queen1")

    #    route2 = Sequence(posInterval3, posInterval4, name = "Queen2")
        if route == 1:
            self.travelRoute = route1
    #    elif route == 2:
    #        self.travelRoute = route2

        self.travelRoute.loop()