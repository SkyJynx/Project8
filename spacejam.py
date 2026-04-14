import math, sys, random
from direct.showbase.ShowBase import ShowBase
from direct.task import Task

from panda3d.core import CollisionTraverser, CollisionHandlerPusher

import classes as classes
import defensepaths as defensePath
import Player as player

import randomplanetplacement as planetPlacement





class SpaceJam(ShowBase):
    def __init__(self):
        ShowBase.__init__(self)
        self.accept('escape', self.quit) # hit 'escape' to exit game window

        self.rootAssetFolder = "./Assets"


        self.traverser = CollisionTraverser()
        self.cTrav = self.traverser
        self.traverser.traverse(self.render)
        self.pusher = CollisionHandlerPusher()
    #    self.traverser.showCollisions(self.render)
        self.setScene()
        self.pusher.addCollider(self.Ship.collisionNode, self.Ship.modelNode)
        self.traverser.addCollider(self.Ship.collisionNode, self.pusher)

    def setScene(self):
        #LOAD UNIVERSE/SKYBOX
        self.Universe = classes.Universe(self.loader, self.rootAssetFolder + "/Universe/Universe.x", self.render, "Universe", self.rootAssetFolder + "/Universe/universe_tex.jpg", (0,0,0), 12000) #note to self to continue trying to get tiling to work in spare time
        #LOAD IN PLANETS
        planetPlacement.placePlanets(self)

        #LOAD IN SPACE STATION
        self.Station = classes.Station(self.loader, self.rootAssetFolder + "/SpaceStation1B/spaceStation.egg", self.render, "Station", self.rootAssetFolder + "/SpaceStation1B/SpaceStation1_Dif2.png", (0, 0, 0), 5)

        #LOAD IN SPACE SHIP
        self.Ship = player.Ship(self.loader, self.taskMgr, self.accept, self.rootAssetFolder + "/Spacejet/spacejet.egg", self.render, "Ship", self.rootAssetFolder + "/Spacejet/spacejet_C.png", (-0, -11000, -2), 5, self.render, self.traverser)

        #LOAD IN STATION DRONES
        fullCycle = 60 
        r = 0.8
        g = 0.8
        b = 0.2
        for j in range(fullCycle):
            classes.ColorDrone.droneCount += 1
            nickName = "Drone" + str(classes.ColorDrone.droneCount)
            defensePath.DrawBaseballSeams(self, self.Station, nickName, j, fullCycle, 2, r, g, b)
        defensePath.CircleX(self, 300, nickName)
        defensePath.CircleY(self, 500, nickName)
        defensePath.CircleZ(self, 350, nickName)


        self.SentinalA = classes.Orbiter(self.loader, self.taskMgr, self.rootAssetFolder + "/DroneDefender/DroneDefender.obj", self.render, "Drone", 6.0, self.rootAssetFolder + "/DroneDefender/octotoad1_auv.png", self.Station, 550, "MLB", self.Ship)

        self.sentinalB = classes.Orbiter(self.loader, self.taskMgr, self.rootAssetFolder + "/DroneDefender/DroneDefender.obj", self.render, "Drone", 6.0, self.rootAssetFolder + "/DroneDefender/octotoad1_auv.png", self.Station, 350, "Cloud", self.Ship)

        self.Wanderer1 = classes.Wanderer(self.loader, self.rootAssetFolder + '/DroneDefender/DroneDefender.obj', self.render, 'Drone', 6.0, self.rootAssetFolder + '/DroneDefender/octotoad1_auv.png', self.Ship, 1)
        self.Wanderer2 = classes.Wanderer(self.loader, self.rootAssetFolder + '/DroneDefender/DroneDefender.obj', self.render, 'Drone', 6.0, self.rootAssetFolder + '/DroneDefender/octotoad1_auv.png', self.Ship, 2)
        
        self.Queen1 = classes.Queen(self.loader, self.rootAssetFolder + '/DroneDefender/DroneDefender.obj', self.render, 'Queen', 36.0, self.rootAssetFolder + '/DroneDefender/octotoad1_auv.png', self.Ship, 1)

        classes.SetCamera(self)
        classes.EnableHUD(self)


    #QUIT
    def quit(self):
        sys.exit()
        self.accept('escape', self.quit)

    
app = SpaceJam()
app.run()