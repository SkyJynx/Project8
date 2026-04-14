import math, random
from panda3d.core import *
import classes as classes

from math import pi, sin, cos

from panda3d.core import NodePath, CollisionNode, CollisionSphere


#BASEBALL - YELLOW
def BaseballSeams(step, numSeams, B, F = 1):
    time = step / float(numSeams) * 2 * math.pi

    F4 = 0
    R = 1

    xxx = math.cos(time) - B * math.cos(3 * time)
    yyy = math.sin(time) + B * math.cos(3 * time)
    zzz = F * math.cos(2 * time) + F4 * math.cos(4 * time)

    rrr = math.sqrt(xxx ** 2 + yyy ** 2 + zzz ** 2)
    
    x = R * xxx / rrr
    y = R * yyy / rrr
    z = R * zzz / rrr

    return Vec3(x, y, z)

def DrawBaseballSeams(self, centralObject, droneName, step, numSeams, radius = 1, r = float, g = float, b = float):
    unitVec = BaseballSeams(step, numSeams, B = 0.4)
    unitVec.normalize()
    position = unitVec * radius * 250 + centralObject.modelNode.getPos()
    classes.ColorDrone(self.loader, "./Assets/DroneDefender/DroneDefender.x", self.render, droneName, "./Assets/DroneDefender/octotoad1_auv.png", position, 5, r, g, b, a = 1.0)
    #  r = 0.8, g = 0.8, b = 0.2, 


#CLOUD - PURPLE
def Cloud(radius = 1):
    x = 2 * random.random() - 1
    y = 2 * random.random() - 1
    z = 2 * random.random() - 1
    unitVec = Vec3(x, y, z)
    unitVec.normalize()
    return unitVec * radius

def DrawCloudDefense(self, centralObject, droneName, r = float, g = float, b = float):
    unitVec = Cloud()
    unitVec.normalize()
    enlarge = centralObject.scaleNote * 1.5
    position = unitVec * enlarge + centralObject.modelNode.getPos()
    classes.ColorDrone(self.loader, "./Assets/DroneDefender/DroneDefender.x", self.render, droneName, "./Assets/DroneDefender/octotoad1_auv.png", position, 10, r, g, b, a = 1.0)




#X - RED
def CircleX(self, xPosition, droneName):

    self.temp = self.loader.loadModel("./Assets/DroneDefender/DroneDefender.x")
    self.temp.setScale(1)

    xPos = xPosition
    a = 0.0
    aIncrement = 0.2
    r = 80

    for i in range(30):
        position = (r * math.cos(a), r * math.sin(a), xPos)

        classes.ColorDrone(self.loader, "./Assets/DroneDefender/DroneDefender.x", self.render, droneName, "./Assets/DroneDefender/octotoad1_auv.png", position, 1,  r = 0.8, g = 0.2, b = 0.2, a = 3.0)

        a += aIncrement


#Y - GREEN
def CircleY(self, yPosition, droneName):
    self.temp = self.loader.loadModel("./Assets/DroneDefender/DroneDefender.x")
    self.temp.setScale(1)
    
    yPos = yPosition
    a = 0.0
    aIncrement = 0.2
    r = 100

    for i in range(30):

        position = (r * math.cos(a), yPos,  r * math.sin(a))

        classes.ColorDrone(self.loader, "./Assets/DroneDefender/DroneDefender.x", self.render, droneName, "./Assets/DroneDefender/octotoad1_auv.png", position, 1,  r = 0.2, g = 0.8, b = 0.2, a = 3.0)

        a += aIncrement


#Z - BLUE
def CircleZ(self, zPosition, droneName ):
    self.temp = self.loader.loadModel("./Assets/DroneDefender/DroneDefender.x")
    self.temp.setScale(1)

    zPos = zPosition
    a = 0.0
    aIncrement = 0.2
    r = 80

    for i in range(30):
        position = (zPos, r * math.sin(a),  r * math.cos(a))

        classes.ColorDrone(self.loader, "./Assets/DroneDefender/DroneDefender.x", self.render, droneName, "./Assets/DroneDefender/octotoad1_auv.png", position, 1,  r = 0.2, g = 0.2, b = 0.8, a = 3.0)

        a += aIncrement


