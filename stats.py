import pygame as pg
pg.display.init()
pg.display.set_mode()

customsize={
    "9":[550,150],
    "11":[550,150],
    "25":[400,200],
    "28":[400,200]
}

def makeSprites(path):
    l=[]
    sh=pg.image.load(f"./ASSETS/UNITS/{path}").convert_alpha()
    for x in range(0,sh.get_size()[0],150 if path[:-4] not in customsize else customsize[path[:-4]][0]):
        l.append(sh.subsurface(pg.Rect(x,0,150,150) if path[:-4] not in customsize else pg.Rect(x,0,*customsize[path[:-4]])))
    return [l,pg.image.load(f"./ASSETS/UNITS/portrait{path}")]

index=30
img=[]

i=0
while i<=index:
    try:
        img.append(makeSprites(f"{i}.png"))
    except Exception as e:
        print(f"ERROR NO {i}.png, e:{e}")
        img.append(None)
    i+=1

stats=[
    { #0
    "name":"Batter",
    "cost":50,
    "cd":60,
    "sprite":img[0][0],
    "range":50,
    "mspeed":2,
    "aspeed":60,
    "dmg":10,
    "hp":100,
    "kb":1,
    "p":{}
},
    { #1
    "name":"Shielder",
    "cost":100,
    "cd":90,
    "sprite":img[1][0],
    "range":1,
    "mspeed":1,
    "aspeed":120,
    "dmg":5,
    "hp": 300,
    "kb":1,
    "p":{
        "pierce":-1
    }
},
{ #2
    "name":"Knight",
    "cost":200,
    "cd":120,
    "sprite":img[2][0],
    "range":70,
    "mspeed":2,
    "aspeed":120,
    "dmg":80,
    "hp":200,
    "kb":1,
    "p":{}
},
{ #3
    "name":"Gunner",
    "cost":400,
    "cd":400,
    "sprite":img[3][0],
    "range":200,
    "mspeed":1,
    "aspeed":120,
    "dmg":20,
    "hp":200,
    "kb":1,
    "p":{}
},
{ #4
    "name":"Rusher",
    "cost":500,
    "cd":60,
    "sprite":img[4][0],
    "range":1,
    "mspeed":4,
    "aspeed":7,
    "dmg":10,
    "hp":300,
    "kb":1,
    "p":{
        "fps":10
    }
},
{ #5
    "name":"Bomber",
    "cost":400,
    "cd":90,
    "sprite":img[5][0],
    "range":50,
    "mspeed":3,
    "aspeed":120,
    "dmg":50,
    "hp":300,
    "kb":1,
    "p":{
        "pierce":-1
    }
},
{ #6
    "name":"Striker",
    "cost":700,
    "cd":300,
    "sprite":img[6][0],
    "range":50,
    "mspeed":1,
    "aspeed":100,
    "dmg":100,
    "hp":500,
    "kb":1,
    "p":{}
},
{ #7
    "name":"Flame Mage",
    "cost":800,
    "cd":300,
    "sprite":img[7][0],
    "range":500,
    "mspeed":1,
    "aspeed":180,
    "dmg":50,
    "hp":300,
    "kb":1,
    "p":{}
},
{ #8
    "name":"Titan",
    "cost":1200,
    "cd":400,
    "sprite":img[8][0],
    "range":1,
    "mspeed":1,
    "aspeed":300,
    "dmg":300,
    "hp":2000,
    "kb":1,
    "p":{
        "pierce":-1
    }
},
{ #9
    "name":"Doomer",
    "cost":1200,
    "cd":800,
    "sprite":img[9][0],
    "range":400,
    "mspeed":1,
    "aspeed":600,
    "dmg":300,
    "hp":100,
    "kb":1,
    "p":{"pierce":-1, "x":-400,
         "animchargeclamp":[3,5],
         "animattackclamp":[6,6]
         }
},
{ #10
    "name":"Butcher",
    "cost":200,
    "cd":120,
    "sprite":img[10][0],
    "range":70,
    "mspeed":2,
    "aspeed":30,
    "dmg":20,
    "hp":200,
    "kb":1,
    "p":{}
},
{ #11
    "name":"Laser",
    "cost":600,
    "cd":400,
    "sprite":img[11][0],
    "range":400,
    "mspeed":1,
    "aspeed":240,
    "dmg":30,
    "hp":100,
    "kb":1,
    "p":{"pierce":-1, "x":-400}
},
{ #12
    "name":"Boxer",
    "cost":300,
    "cd":300,
    "sprite":img[12][0],
    "range":50,
    "mspeed":1,
    "aspeed":400,
    "dmg":300,
    "hp":300,
    "kb":1,
    "p":{}
},
{ #13
    "name":"Sniper",
    "cost":500,
    "cd":400,
    "sprite":img[13][0],
    "range":400,
    "mspeed":1,
    "aspeed":400,
    "dmg":100,
    "hp":100,
    "kb":1,
    "p":{}
},
{ #14
    "name":"Brick",
    "cost":300,
    "cd":120,
    "sprite":img[14][0],
    "range":1,
    "mspeed":1,
    "aspeed":120,
    "dmg":5,
    "hp":1000,
    "kb":1,
    "p":{}
},
{ #15
    "name":"Earth Brick",
    "cost":1000,
    "cd":120,
    "sprite":img[15][0],
    "range":1,
    "mspeed":1,
    "aspeed":120,
    "dmg":50,
    "hp":1500,
    "kb":1,
    "p":{
        "traits":["earth"]
    }
},
{ #16
    "name":"Tree",
    "cost":600,
    "cd":600,
    "sprite":img[16][0],
    "range":1,
    "mspeed":5,
    "aspeed":20,
    "dmg":4,
    "hp":100,
    "kb":1,
    "p":{
        "spell":True,
        "animattackclamp":[0,1],
        "fps":10,
        "knockback":{
            "chance":1,
            "distance":10
        }
    }
},
{ #17
    "name":"Ranger",
    "cost":500,
    "cd":400,
    "sprite":img[17][0],
    "range":200,
    "mspeed":1,
    "aspeed":240,
    "dmg":15,
    "hp":400,
    "kb":1,
    "p":{
    "pierce":-1,
    "knockback":{
        "chance":50,
        "distance":100
    }
         }
},
{ #18
    "name": "Red Recruit",
    "cost": 700,
    "cd": 200,
    "sprite": img[18][0],
    "range": 50,
    "mspeed": 2,
    "aspeed": 20,
    "dmg": 10,
    "hp": 600,
    "kb": 1,
    "p":{
        "target": ["earth"],
        "strong": True
    } 
},
{ #19
    "name":"Doomer II",
    "cost":800,
    "cd":200,
    "sprite":img[19][0],
    "range":1,
    "mspeed":3,
    "aspeed":200,
    "dmg":50,
    "hp":1500,
    "kb":1,
    "p":{"pierce":-1, 
            "animchargeclamp":[3,5],
            "animattackclamp":[6,6],
            "target": ["earth"],
            "strong": True,
            "knockback":{
                "chance": 70,
                "distance": 200
            }
            }
},
{ #20
    "name":"Kamikaze",
    "cost": 600,
    "cd": 600,
    "sprite": img[20][0],
    "range": 30,
    "mspeed": 3,
    "aspeed": 200,
    "dmg": 2000,
    "hp": 600,
    "kb": 1,
    "p":{
        "pierce": -1,
        "animchargeclamp":[3,4],
        "animattackclamp":[5,5],
        "knockback":{
            "chance": 100,
            "distance": 150
        },
        "kamikaze": True,
        "antiTower": False
    }
},
{ #21
    "name": "Magic Tesla",
    "cost": 600,
    "cd": 200,
    "sprite": img[21][0],
    "range": 200,
    "mspeed": 2,
    "aspeed": 90,
    "dmg": 75,
    "hp": 500,
    "kb": 1,
    "p":{
        "animchargeclamp": [3,5],
        "animattackclamp": [6,6],
        "knockback":{
            "chance": 10,
            "distance": 50
        }
    }
},
{ #22
    "name": "The Tank",
    "cost": 1500,
    "cd": 600,
    "sprite": img[22][0],
    "range": 200,
    "mspeed": 1,
    "aspeed": 240,
    "dmg": 200,
    "hp": 2000,
    "kb": 1,
    "p":{
        "pierce": -1
    }
},
{ #23
    "name": "Earth Destroyer",
    "cost": 5000,
    "cd": 600,
    "sprite": img[23][0],
    "range": 100,
    "mspeed": 1,
    "aspeed": 300,
    "dmg": 200,
    "hp": 5000,
    "kb": 1,
    "p":{
        "traits": ["earth"],
        "pierce": -1
    }
},
{ #24
    "name": "Walter",
    "cost": 500,
    "cd": 400,
    "sprite": img[24][0],
    "range": 50,
    "mspeed": 1,
    "aspeed": 120,
    "dmg": 50,
    "hp": 200,
    "kb": 1,
    "p":{
        "pierce": -1
    }
},
{ #25
    "name": "Earth Devouer",
    "cost": 10000,
    "cd": 400,
    "sprite": img[25][0],
    "range": 200,
    "mspeed": 0.7,
    "aspeed": 360,
    "dmg": 200,
    "hp": 5000,
    "kb": 1,
    "p":{
        "animchargeclamp": [3,4],
        "animattackclamp": [5,6],
        "x":-250,
        "y":-50,
        "traits":["earth"],
        "pierce": -1,
        "knockback":{
            "chance":100,
            "distance": 150
        },
        "slow":{
            "chance":100,
            "tick":240
            }
    }
},
{ #26
    "name": "Painter",
    "cost": 550,
    "cd": 400,
    "sprite": img[26][0],
    "range": 50,
    "mspeed": 1.1,
    "aspeed": 180,
    "dmg": 50,
    "hp": 500,
    "kb": 1,
    "p":{
        "target": ["earth"],
        "slow":{
            "chance": 50,
            "tick": 120
        }
    }
},
{ #27
    "name": "Assasin",
    "cost": 400,
    "cd": 400,
    "sprite": img[27][0],
    "range": 50,
    "mspeed": 2.5,
    "aspeed": 30,
    "dmg": 50,
    "hp": 600,
    "kb": 1,
    "p":{}
},
{ #28
    "name": "The True Devouer",
    "cost": 30000,
    "cd": 1800,
    "sprite": img[28][0],
    "range": 200,
    "mspeed": 0.5,
    "aspeed": 360,
    "dmg": 500,
    "hp": 10000,
    "kb": 1,
    "p":{
        "animchargeclamp": [3,4],
        "animattackclamp": [5,6],
        "x":-250,
        "y":-50,
        "traits":["fire"],
        "pierce": -1,
        "knockback":{
            "chance":100,
            "distance": 400
        },
        "slow":{
            "chance":100,
            "tick":800
            }
    }
},
{ #29
    "name": "Speedster",
    "cost": 1200,
    "cd": 400,
    "sprite": img[29][0],
    "range": 50,
    "mspeed": 4.5,
    "aspeed": 25,
    "dmg": 150,
    "hp": 1000,
    "kb": 1,
    "p":{
        "animattackclamp":[4,6],
        "fps":10
    }
},
{ #30
    "name":"Ice Mage",
    "cost":800,
    "cd":300,
    "sprite":img[30][0],
    "range":500,
    "mspeed":1,
    "aspeed":180,
    "dmg":30,
    "hp":300,
    "kb":1,
    "p":{
        "pierce":-1,
        "target": ["fire"],
        "slow":{
            "chance":30,
            "tick":60
        }
    }
},
]