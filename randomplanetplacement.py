import random
import classes as classes
import defensepaths as defensePath
import classes as classes


def placePlanets(self):
    #Determines the number of planets to cycle through - CANNOT HANDLE A PLANET COUNT HIGHER THAN 12!
    planetCount = 12
    defenseCount = 0
    usedTextures = []
    
    q1x = ()
    q1y = ()
    q1z = ()
    
    q2x = ()
    q2y = ()
    q2z = ()
    
    q3x = ()
    q3y = ()
    q3z = ()
    
    q4x = ()
    q4y = ()
    q4z = ()
    
    q5x = ()
    q5y = ()
    q5z = ()
    
    q6x = ()
    q6y = ()
    q6z = ()

    for i in range(planetCount):
        #Determines the "quadrant" in which each planet will be generated. This helps ensure the whole universe is filled & planets aren't all stacked on top of each other.
        quad = i + 1
        #safeguard to prevent errors in case I for some mysterious reason have moe than 6 planets in planetCount
        if quad > 12:
             quad = i - 12
        if quad > 6:
            quad = i - 6
        if quad < 1:
            quad = 1

        planetName = "planet" + str(i +1)
        #randomly generates base coordinates
        x = random.randint(300, 7000)
        y = random.randint(300, 7000)
        z = random.randint(300, 7000)

        #ensures the planets won't be too massive if they're closer to the central station, & that planets farther away can be bigger
        if x <= 1000 or y <= 1000 or z <= 1000:
                maxPlanetSize = 250
        elif (x <= 2000 and x > 1000) or (y <= 2000 and y > 1000) or (z <= 2000 and z > 1000):
                maxPlanetSize = 500
        elif (x <= 7000 and x > 2000) or (y <= 7000 and y > 2000) or (z <= 7000 and z > 2000):
                maxPlanetSize = 700

        halfMPS = round(maxPlanetSize / 2)

        #sets the coordinates appropriately based on which quadrant the planet will be in.
        if quad is 1:
            x = x
            y = y
            z = z
            #ensures the planets do not overlap
            if i > 6 and (x == q1x or x in range(q1x, q1x + halfMPS)):
                x = int(x + halfMPS + 100)
                print(planetName + " x coordinate moved to: " + str(x))
            elif i > 6 and (x == q1x or x in range(q1x, q1x - halfMPS)):
                x = int(x - halfMPS - 100)
                print(planetName + " x coordinate moved to: " + str(x))
            if i > 6 and (y == q1y or y in range(q1y, q1y + halfMPS)):
                y = int(y + halfMPS + 100)
                print(planetName + " y coordinate moved to: " + str(y))
            elif i > 6 and (y == q1y or y in range(q1y, q1y - halfMPS)):
                y = int(y - halfMPS - 100)
                print(planetName + " y coordinate moved to: " + str(y))
            if i > 6 and (z == q1z or z in range(q1z, q1z + halfMPS)):
                z = int(z + halfMPS + 100)
                print(planetName + " z coordinate moved to: " + str(z))
            elif i > 6 and (z == q1z or z in range(q1z, q1z - halfMPS)):
                z = int(z - halfMPS - 100)
                print(planetName + " z coordinate moved to: " + str(z))

            q1x = (x)
            q1y = (y)
            q1z = (z)

        elif quad is 2:
            x = -x
            y = y
            z = z
            #ensures the planets do not overlap
            if i > 6 and (x == q2x or x in range(q2x, q2x + halfMPS)):
                x = int(x + halfMPS + 100)
                print(planetName + " x coordinate moved to: " + str(x))
            elif i > 6 and (x == q2x or x in range(q2x, q2x - halfMPS)):
                x = int(x - halfMPS - 100)
                print(planetName + " x coordinate moved to: " + str(x))
            if i > 6 and (y == q2y or y in range(q2y, q2y + halfMPS)):
                y = int(y + halfMPS + 100)
                print(planetName + " y coordinate moved to: " + str(y))
            elif i > 6 and (y == q2y or y in range(q2y, q2y - halfMPS)):
                y = int(y - halfMPS - 100)
                print(planetName + " y coordinate moved to: " + str(y))
            if i > 6 and (z == q2z or z in range(q2z, q2z + halfMPS)):
                z = int(z + halfMPS + 100)
                print(planetName + " z coordinate moved to: " + str(z))
            elif i > 6 and (z == q2z or z in range(q2z, q2z - halfMPS)):
                z = int(z - halfMPS - 100)
                print(planetName + " z coordinate moved to: " + str(z))

            q2x = (x)
            q2y = (y)
            q2z = (z)

        elif quad is 3:
            x = -x
            y = -y
            z = z
            #ensures the planets do not overlap
            if i > 6 and (x == q3x or x in range(q3x, q3x + halfMPS)):
                x = int(x + halfMPS + 100)
                print(planetName + " x coordinate moved to: " + str(x))
            elif i > 6 and (x == q3x or x in range(q3x, q3x - halfMPS)):
                x = int(x - halfMPS - 100)
                print(planetName + " x coordinate moved to: " + str(x))
            if i > 6 and (y == q3y or y in range(q3y, q3y + halfMPS)):
                y = int(y + halfMPS + 100)
                print(planetName + " y coordinate moved to: " + str(y))
            elif i > 6 and (y == q3y or y in range(q3y, q3y - halfMPS)):
                y = int(y - halfMPS - 100)
                print(planetName + " y coordinate moved to: " + str(y))
            if i > 6 and (z == q3z or z in range(q3z, q3z + halfMPS)):
                z = int(z + halfMPS + 100)
                print(planetName + " z coordinate moved to: " + str(z))
            elif i > 6 and (z == q3z or z in range(q3z, q3z - halfMPS)):
                z = int(z - halfMPS - 100)
                print(planetName + " z coordinate moved to: " + str(z))
            q3x = (x)
            q3y = (y)
            q3z = (z)

        elif quad is 4:
            x = -x
            y = -y
            z = -z
            #ensures the planets do not overlap
            if i > 6 and (x == q4x or x in range(q4x, q4x + halfMPS)):
                x = int(x + halfMPS + 100)
                print(planetName + " x coordinate moved to: " + str(x))
            elif i > 6 and (x == q4x or x in range(q4x, q4x - halfMPS)):
                x = int(x - halfMPS - 100)
                print(planetName + " x coordinate moved to: " + str(x))
            if i > 6 and (y == q4y or y in range(q4y, q4y + halfMPS)):
                y = int(y + halfMPS + 100)
                print(planetName + " y coordinate moved to: " + str(y))
            elif i > 6 and (y == q4y or y in range(q4y, q4y - halfMPS)):
                y = int(y - halfMPS - 100)
                print(planetName + " y coordinate moved to: " + str(y))
            if i > 6 and (z == q4z or z in range(q4z, q4z + halfMPS)):
                z = int(z + halfMPS + 100)
                print(planetName + " z coordinate moved to: " + str(z))
            elif i > 6 and (z == q4z or z in range(q4z, q4z - halfMPS)):
                z = int(z - halfMPS - 100)
                print(planetName + " z coordinate moved to: " + str(z))

            q4x = (x)
            q4y = (y)
            q4z = (z)

        elif quad is 5:
            x = x
            y = -y
            z = -z
            #ensures the planets do not overlap
            if i > 6 and (x == q5x or x in range(q5x, q5x + halfMPS)):
                x = int(x + halfMPS + 100)
                print(planetName + " x coordinate moved to: " + str(x))
            elif i > 6 and (x == q5x or x in range(q5x, q5x - halfMPS)):
                x = int(x - halfMPS - 100)
                print(planetName + " x coordinate moved to: " + str(x))
            if i > 6 and (y == q5y or y in range(q5y, q5y + halfMPS)):
                y = int(y + halfMPS + 100)
                print(planetName + " y coordinate moved to: " + str(y))
            elif i > 6 and (y == q5y or y in range(q5y, q5y - halfMPS)):
                y = int(y - halfMPS - 100)
                print(planetName + " y coordinate moved to: " + str(y))
            if i > 6 and (z == q5z or z in range(q5z, q5z + halfMPS)):
                z = int(z + halfMPS + 100)
                print(planetName + " z coordinate moved to: " + str(z))
            elif i > 6 and (z == q5z or z in range(q5z, q5z - halfMPS)):
                z = int(z - halfMPS - 100)
                print(planetName + " z coordinate moved to: " + str(z))

            q5x = (x)
            q5y = (y)
            q5z = (z)

        elif quad is 6:
            x = x
            y = y
            z = -z
            #ensures the planets do not overlap
            if i > 6 and (x == q6x or x in range(q6x, q6x + halfMPS)):
                x = int(x + halfMPS + 100)
                print(planetName + " x coordinate moved to: " + str(x))
            elif i > 6 and (x == q6x or x in range(q6x, q6x - halfMPS)):
                x = int(x - halfMPS - 100)
                print(planetName + " x coordinate moved to: " + str(x))
            if i > 6 and (y == q6y or y in range(q6y, q6y + halfMPS)):
                y = int(y + halfMPS + 100)
                print(planetName + " y coordinate moved to: " + str(y))
            elif i > 6 and (y == q6y or y in range(q6y, q6y - halfMPS)):
                y = int(y - halfMPS - 100)
                print(planetName + " y coordinate moved to: " + str(y))
            if i > 6 and (z == q6z or z in range(q6z, q6z + halfMPS)):
                z = int(z + halfMPS + 100)
                print(planetName + " z coordinate moved to: " + str(z))
            elif i > 6 and (z == q6z or z in range(q6z, q6z - halfMPS)):
                z = int(z - halfMPS - 100)
                print(planetName + " z coordinate moved to: " + str(z))

            q6x = (x)
            q6y = (y)
            q6z = (z)
        
        #sets which texture to pull for the planet
        texno = (random.randint(1,28))
        #ensures no texture is used twice
        print(usedTextures)
        while texno in usedTextures:
            print(planetName + " duplicate texture " + str(texno) + ". Resolving...")
            texno = (random.randint(1,28))
        usedTextures.append(texno)


        texno = "planet" + str(texno)
        tex = (self.rootAssetFolder + "/Planets/" + str(texno) + "_tex.jpg")

        #Sets the size of the planet randomly within reasonable parameters.
        planetSize = random.randint(250, maxPlanetSize)

        #Actually loads the planet
        self.Planet = classes.Planet(self.loader, self.rootAssetFolder + "/Planets/protoPlanet.x", self.render, planetName, tex, (x, y, z), planetSize)

        #RANDOM DRONE DEFENSE ASSIGNMENT
        fullCycle = 60
        #checks to ensure there's a minimum of 4 drone defenses
        if defenseCount < 4:
            defensePick = random.randint(1,2)
        elif defenseCount >= 4 and defenseCount <=8:
            defensePick = random.randint(1,3)
        elif defenseCount > 8:
            defensePick = 3

        #sets which drone defense style to use
        if defensePick > 2:
             defenseStyle = "None"
        elif defensePick == 2:
            defenseStyle = "BaseBall"
            defenseCount = defenseCount + 1
            #LOAD IN DRONES
            r = random.random()
            g = random.random()
            b = random.random()
            for j in range(fullCycle):
                classes.ColorDrone.droneCount += 1
                nickName = "Drone" + str(classes.ColorDrone.droneCount)
                defensePath.DrawBaseballSeams(self, self.Planet, nickName, j, fullCycle, 2, r, g, b)
        elif defensePick == 1:
            defenseStyle = "Cloud"
            defenseCount = defenseCount + 1
            #LOAD IN DRONES
            r = random.random()
            g = random.random()
            b = random.random()
            for j in range(fullCycle):
                classes.ColorDrone.droneCount += 1
                nickName = "Drone" + str(classes.ColorDrone.droneCount)
                defensePath.DrawCloudDefense(self, self.Planet, nickName,   r, g, b)
        
        #assigns an orbing drone pattern to each planet
        orbitPick = random.randint(1,2)
        if orbitPick == 1:
            self.Sentinal1 = classes.Orbiter(self.loader, self.taskMgr, self.rootAssetFolder + "/DroneDefender/DroneDefender.obj", self.render, "Drone", 6.0, self.rootAssetFolder + "/DroneDefender/octotoad1_auv.png", self.Planet, planetSize + 120, "MLB", self.Planet)
        elif orbitPick == 2:
            self.sentinal2 = classes.Orbiter(self.loader, self.taskMgr, self.rootAssetFolder + "/DroneDefender/DroneDefender.obj", self.render, "Drone", 6.0, self.rootAssetFolder + "/DroneDefender/octotoad1_auv.png", self.Planet, planetSize + 120, "Cloud", self.Planet)

             
        #prints the planet quadrant, name, coordinates, size, and which texture is used
        print(quad, planetName, x, y, z, planetSize, tex, defenseStyle)