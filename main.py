import os
import sys

if getattr(sys, "frozen", False):
    EXE_DIR = os.path.dirname(sys.executable)
else:
    EXE_DIR = os.path.dirname(os.path.abspath(__file__))

os.chdir(EXE_DIR)

ASSETS_DIR = os.path.join(EXE_DIR, "ASSETS")
SAVE_PATH = os.path.join(EXE_DIR, "save.json")

from consts import *
from functions import *
from classes import *
from campaign import *
from rooms import *



v=1.1

if online and mainEventData["version"]==v:
    online=True
else:
    online=False

def closePopup():
    global popup
    popup=0
 
if online:
    if "popup" in mainEventData:
        ppOnline=pgp.advanced.Popup(rPopup,pgp.Surface.mergeSurface(
            *[globals()[mainEventData["popup"]["font"]].render(i,True,"black") for i in mainEventData["popup"]["text"]]
        ),
        borderRadius=20, flags={"closeButton":closePopup})
        
        if popup!=2:
            popup="online"
            
if online:
    if "slot" in mainEventData:
        onlineGatcha=True
        onlineGatchaName=mainEventData["slot"]["name"]
        onlineGatchaChoice=mainEventData["slot"]["choice"]
        
        tSlot3=font2.render(f"{onlineGatchaName} Slot Tokens:",True,"black")
        rSlot3=tSlot3.get_rect(x=40,y=310)
        xSlot3=rSlot3.right
        
        onlineGatchaBanner=mainEventData["slot"]["banner"]
        
        tSlot6=font7.render(onlineGatchaName.upper(),True,"white")
        rSlot6=tSlot6.get_rect(centerx=960,centery=570)
        
    if "stages" in mainEventData:
        onlineEvents=True
        
        levelEvent=mainEventData["stages"]

defaultData["version"]=v


    


playSong(sSong1,-1,0.2)

def loadData():
    global newVersion,stages,completed,goodlist,equip,research,efficiency,fLoadout,fShop,fGatcha,xp,evillist,slot,slotId
    data=Json.load(SAVE_PATH)
    if data["version"]<v:
        data=defaultData|data
        newVersion=True
    stages=data["stages"]
    completed=data["completed"]
    goodlist=data["units"]
    equip=data["loadout"]
    research=data["research"]
    efficiency=data["efficiency"]
    fLoadout=data["fLoadout"]
    fShop=data["fShop"]
    fGatcha=data["fGatcha"]
    xp=data["xp"]
    evillist=data["evils"]
    slot=data["slot"]
    slotId=data["slotId"]
    
    evillist.sort()
    
def saveData():
    evillist.sort()
    data={
        "version":v,
        "stages":stages,
        "completed":completed,
        "units":goodlist,
        "loadout":equip,
        "research":research,
        "efficiency":efficiency,
        "fLoadout":fLoadout,
        "fShop":fShop,
        "fGatcha":fGatcha,
        "xp":xp,
        "evils":evillist,
        "slot":slot,
        "slotId":slotId
    }
    Json.save(data,SAVE_PATH)

if not pgp.pyplus.fileExists(SAVE_PATH):
    Json.save(defaultData,SAVE_PATH)
    newGame=1
    popup=5
else:
    newGame=0
loadData()

if online and "slot" in mainEventData:
    if slotId!=mainEventData["slot"]["id"]:
        slotId=mainEventData["slot"]["id"]
        slot[2]=0

def goto(num,flags=None):
    if type(flags)!=list:
        flags=[flags]
    global room,prevrooms,leftclick
    leftclick=0
    if room!=4:
        prevrooms.append(room)
    else:
        try:
            prevrooms.pop(-1)
        except:
            pass
    room=num
    
    if "closePopup" in flags:
        closePopup()
    
    if num==2:
        global storyIndex,storyButtons
        storyIndex=0
        
        storyButtons=getStoryButtons(globals()[flags[0]])
        
        if flags!=[None]:
            global gauntletName
            gauntletName=flags[0]
        
    if num==3:
        global levelIndex,levelButtons
        if "ignore" not in flags and "keepIndex" not in flags: levelIndex=0
        if not "ignore" in flags:
            levelButtons=getLevelButtons(story,True if "keepIndex" in flags else False)
        
    if num==4:
        global hp1,hp2,loadout,goods,evils,mon,eff,aimon1,aimon2,ai2choice,visualEffect,bossTriggered
        
        if "song" not in level:
            song=sSong2
        playSong(song,-1,0.2,True)
        
        ai2choice=None
        
        hp1=100
        hp2=level["hp"]
        
        if "visual" not in level:
            visualEffect=0
        else:
            visualEffect=level["visual"]
        
        mon=0
        eff=0.5*(1+efficiency/5 if efficiency>1 else 1)
        
        bossTriggered=False
        
        aimon1=0
        aimon2=0
        
        goods[:]=[]
        evils[:]=[]
        
        loadout=[
            {
                "index":stats[i],
                "cost":stats[i]["cost"],
                "cd":stats[i]["cd"],
                "tick":stats[i]["cd"]
            } if i!=None else
            {
                "index":None,
                "cost":0,
                "cd":0,
                "tick":0
            } for i in equip
        ]
        
    else:
        playSong(sSong1,-1,0.2)
    
def goback(flags=None):
    global room,popup
    if room!=4:
        if flags=="closePopup": popup=0
        if prevrooms!=[]:
            room=prevrooms[-1]
            prevrooms.pop(-1)
        else:
            popup=1
    else: popup=4
    

    
def Quit():
    global run
    run=0

def setPopup(num,flags=None):
    global popup
    if flags=="disableLeftclick":
        global leftclick
        leftclick=0
    popup=num

def selectStory(gauntlet,storyIndex):
    global story
    
    story=gauntlet[storyIndex]
    goto(3)
    
def selectLevel(_level):
    global level
    level=_level
    goto(4)

def getStoryButtons(gauntlet:list):
    
    buttons=[]
    i=0
    for o,story in enumerate(gauntlet):
        if not( ( ("id" not in story and any(u[1]==o for u in stages)) or ("id" in story and any(u[1]==story["id"] for u in stages)) ) or ("required" in story and story["required"] in completed)):
            continue
        buttons.append(pgp.advanced.Button(
            pg.Rect(cx-400,400+i*400,800,300),
            story["name"],
            selectStory,
            fontName=sFont1Bold,
            fontSize=75,
            hoverEffect="popup",
            borderRadius=20,
            flags={"hoverSfx":sSfx1,"clickSfx":sSfx2,"functionParameters":[gauntlet,i]}
        ))
        i+=1
    return buttons

def getLevelButtons(story,flags):
    buttons=[]
    
    gauntlet=globals()[gauntletName]
    
    storyIndex=gauntlet.index(story)
    
    if flags==False:
        x=0
    else:
        x=700*levelIndex
    
    for i,level in enumerate(story["levels"]):
        rect=pg.Rect(cx-300+i*700-x,400,600,200)
        
        if (("id" not in story and [gauntletName,storyIndex,i] in stages) or ("id" in story and [gauntletName,story["id"],i] in stages)) or "unlocked" in story["levels"][i]:
        
            buttons.append(pgp.advanced.Button(
                rect,
                level["name"],
                selectLevel,
                fontName=sFont1Bold,
                fontSize=75,
                hoverEffect="popup",
                borderRadius=20,
                flags={"hoverSfx":sSfx1,"clickSfx":sSfx2,"functionParameters":[story["levels"][i]]}
            ))
            
        else:
            buttons.append(pgp.advanced.Button(
                rect,
                "???",
                lambda: None,
                bgColor="gray",
                fontName=sFont1Bold,
                fontSize=75,
                hoverEffect="popup",
                borderRadius=20,
                flags={"hoverSfx":sSfx1}
            ))
            
    return buttons

def toggleInfoMenu():
    global bInfo,infomenu
    if infomenu==0:
        infomenu=1
        bInfo.text="Close"
    else:
        infomenu=0
        bInfo.text="Info"
        
def setGatcha(num):
    global gatchaSlot
    gatchaSlot=num
    
def rollSlot(count):
    global slot,leftclick
    leftclick=False
    
    if slot[gatchaSlot]>=count:
    
        slot[gatchaSlot]-=count
        
        
        
        if gatchaSlot in [0,1]:
            for _ in range(count):
                slotRemaining.append(random.choice(slotChoices[gatchaSlot]))
                if slotRemaining[-1] not in goodlist:
                    goodlist.append(slotRemaining[-1])
                
        else:
            for _ in range(count):
                slotRemaining.append(random.choice(onlineGatchaChoice))
                if slotRemaining[-1] not in goodlist:
                    goodlist.append(slotRemaining[-1])
    

bPlay=pgp.advanced.Button(r,"PLAY",goto,"white",CbackgroundLine,"black","Font",sFont1Bold,75,"popup",20,{"hoverSfx":sSfx1,"clickSfx":sSfx2,"functionParameters":[1]})
bCredits=pgp.advanced.Button(rSettings,"Credits",goto,"white",CbackgroundLine,"black","Font",sFont1Bold,75,"popup",20,{"hoverSfx":sSfx1,"clickSfx":sSfx2,"functionParameters":[7]})
bQuit=pgp.advanced.Button(rQuit,"Quit",setPopup,"white",CbackgroundLine,"black","Font",sFont1Bold,75,"popup",20,{"hoverSfx":sSfx1,"clickSfx":sSfx2,"functionParameters":[1,"disableLeftclick"]})
bCampaign=pgp.advanced.Button(r,"Campaign",goto,"white",CbackgroundLine,"black","Font",sFont1Bold,75,"popup",20,{"hoverSfx":sSfx1,"clickSfx":sSfx2,"functionParameters":[2,"campaign"]})
bEvents=pgp.advanced.Button(rSettings,"Events",goto,"white",CbackgroundLine,"black","Font",sFont1Bold,75,"popup",20,{"hoverSfx":sSfx1,"clickSfx":sSfx2,"functionParameters":[2,"levelEvent"]})
bEquip=pgp.advanced.Button(rEquip,"Loadout",goto,lineColor=CbackgroundLine,fontSize=75,fontName=sFont1Bold,hoverEffect="popup",borderRadius=20,flags={"hoverSfx":sSfx1,"clickSfx":sSfx2,"functionParameters":[5]})
bShop=pgp.advanced.Button(rShop,"Shop",goto,lineColor=CbackgroundLine,fontSize=75,fontName=sFont1Bold,hoverEffect="popup",borderRadius=20,flags={"hoverSfx":sSfx1,"clickSfx":sSfx2,"functionParameters":[6]})
bEvils=pgp.advanced.Button(rEvils,"Evils",goto,lineColor=CbackgroundLine,fontSize=75,fontName=sFont1Bold,hoverEffect="popup",borderRadius=20,flags={"hoverSfx":sSfx1,"clickSfx":sSfx2,"functionParameters":[8]})
bGatcha=pgp.advanced.Button(rGatcha,"Slot",goto,lineColor=CbackgroundLine,fontSize=75,fontName=sFont1Bold,hoverEffect="popup",borderRadius=20,flags={"hoverSfx":sSfx1,"clickSfx":sSfx2,"functionParameters":[9]})

bGatcha0=pgp.advanced.Button(pg.Rect(30,135,600,150),"Classic",setGatcha,fontName=sFont1Bold,fontSize=100,borderRadius=20,hoverEffect="bgColor",flags={"hoverSfx":sSfx1,"clickSfx":sSfx2,"functionParameters":[0]})
bGatcha1=pgp.advanced.Button(pg.Rect(660,135,600,150),"Advanced",setGatcha,fontName=sFont1Bold,fontSize=100,borderRadius=20,hoverEffect="bgColor",flags={"hoverSfx":sSfx1,"clickSfx":sSfx2,"functionParameters":[1]})
bGatcha2=pgp.advanced.Button(pg.Rect(1290,135,600,150),onlineGatchaName,setGatcha,fontName=sFont1Bold,fontSize=100,borderRadius=20,hoverEffect="bgColor",flags={"hoverSfx":sSfx1,"clickSfx":sSfx2,"functionParameters":[2]})

bGatcha3=pgp.advanced.Button(pg.Rect(100,830,800,200),"Roll 1",rollSlot,"red",textColor="white",fontName=sFont1Bold,fontSize=150,hoverEffect="popup",borderRadius=20,flags={"hoverSfx":sSfx1,"functionParameters":[1]})
bGatcha4=pgp.advanced.Button(pg.Rect(1020,830,800,200),"Roll 10",rollSlot,"red",textColor="white",fontName=sFont1Bold,fontSize=150,hoverEffect="popup",borderRadius=20,flags={"hoverSfx":sSfx1,"functionParameters":[10]})

bInfo=pgp.advanced.Button(pg.Rect(50,1010,150,60),"Info",toggleInfoMenu,fontName=sFont1Bold,fontSize=40,hoverEffect="popup",borderRadius=20,flags={"hoverSfx":sSfx1,"clickSfx":sSfx2})

bDebugClose=pgp.advanced.Button(pg.Rect(0,880,200,100),"close",closePopup,fontName=sFont1,)

ppQuit=pgp.advanced.Popup(rPopup,font2.render("Are you sure you want to quit",True,"black"),
                          buttons=[
                              pgp.advanced.Button(pg.Rect(100,650,700,200),"Yes",Quit,"lightgray",fontName=sFont1Bold,fontSize=75,hoverEffect="popup",borderRadius=20,flags={"hoverSfx":sSfx1}),
                              pgp.advanced.Button(pg.Rect(900,650,700,200),"No",closePopup,"lightgray",fontName=sFont1Bold,fontSize=75,hoverEffect="popup",borderRadius=20,flags={"hoverSfx":sSfx1})
                              ],
                          borderRadius=20)

ppPause=pgp.advanced.Popup(rPopup,font2.render("Game Paused",True,"black"),
buttons=[
    pgp.advanced.Button(pg.Rect(50,650,500,200),"Exit",goto,"lightgray",fontName=sFont1Bold,fontSize=75,hoverEffect="popup",borderRadius=20,flags={"hoverSfx":sSfx1,"functionParameters":[3,["closePopup","ignore"]]}),
    pgp.advanced.Button(pg.Rect(600,650,500,200),"Back",closePopup,"lightgray",fontName=sFont1Bold,fontSize=75,hoverEffect="popup",borderRadius=20,flags={"hoverSfx":sSfx1}),
    pgp.advanced.Button(pg.Rect(1150,650,500,200),"Restart",goto,"lightgray",fontName=sFont1Bold,fontSize=75,hoverEffect="popup",borderRadius=20,flags={"hoverSfx":sSfx1,"functionParameters":[4,"closePopup"]}),
    ],
borderRadius=20)

ppNewGame=pgp.advanced.Popup(rPopup,pgp.Surface.mergeSurface(
                        font2.render("Welcome to Battle Sticks Remastered!",True,"black"),
                        font4.render("This is a Remaster of a game I made a few years ago.",True,"black"),
                        font4.render("The game is pretty hard but you should still try to beat it.",True,"black"),
                        font4.render("The game is both mouse and keyboard.",True,"black"),
                        font4.render("Sadly I still don't have the full hotkey list but coming soon!",True,"black"),
                        font4.render("Keep in mind that this is in development and not complete.",True,"black"),
                        font4.render("Have Fun!",True,"black"),
                        pg.Surface((0,100)),
                        font4.render("                                                                                            -acXelorate",True,"black"),
                        font2.render("",True,"black"),
                        center=False),
buttons=[
    pgp.advanced.Button(pg.Rect(100,650,700,200),"Ok",closePopup,"lightgray",fontName=sFont1Bold,fontSize=75,hoverEffect="popup",borderRadius=20,flags={"hoverSfx":sSfx1}),
    pgp.advanced.Button(pg.Rect(900,650,700,200),"Discord",pgp.advanced.openLink,"lightgray",fontName=sFont1Bold,fontSize=75,hoverEffect="popup",borderRadius=20,flags={"hoverSfx":sSfx1,"functionParameters":[slDiscord,True]})
    ],
borderRadius=20)

#l=pgp.advanced.Link("Click Me",[100,500],"youtube.com",font1,(100,0,0),(150,0,0),(255,0,0),20)

while run:
    leftclick=0
    rightclick=0
    left=0
    right=0
    up=0
    down=0
    enter=0
    
    events=pg.event.get()
    for event in events:
        if event.type==pg.QUIT:
            run=0
        if event.type==pg.KEYDOWN:
            if event.key==pg.K_ESCAPE and popup==0:
                goback()
            if event.key==pg.K_F5:
                popup=1
            if event.key==pg.K_F9:
                popup=-1
            if event.key==pg.K_LEFT:
                left=1
            if event.key==pg.K_RIGHT:
                right=1
            if event.key==pg.K_UP:
                up=1
            if event.key==pg.K_DOWN:
                down=1
            if event.key in [pg.K_RETURN, pg.K_KP_ENTER]:
                enter=1
        if event.type==pg.MOUSEBUTTONDOWN:
            if event.button==1:
                leftclick=1
                holding=True
            if event.button==3:
                rightclick=1
        if event.type==pg.MOUSEBUTTONUP:
            if event.button==1:
                holding=False
        if event.type==pg.MOUSEWHEEL:
            if event.y>0:
                up=1
                left=1
            if event.y<0:
                down=1
                right=1
                
    oldMousex,oldMousey = mousex,mousey
    mousex,mousey=pg.mouse.get_pos()
    mx,my=pgp.point.get_smart_point2(mousex,mousey,cam)
    
    if holding:
        rx=mousex-oldMousex
        ry=mousey-oldMousey
        
        if rx>25:
            left=True
            
        if rx<-25:
            right=True
            
        if ry>25:
            up=True
            
        if ry<-25:
            down=True
    
    keys=pg.key.get_pressed()
    
    if room in [0,1,2,3]:
        window.fill(Cbackground)
        visual.backgroundEffect()
        visual.drawTitle()
        
        if not online:
            pgp.blit(window,cam,tTitle3,rtTitle3)
        
    if room in [5,6,7,8,9,10]:
        window.fill(Cbackground)
        visual.backgroundEffect()
        
    if room in [1,2,3]:
        if fLoadout:
            buttonStep(bEquip,popup,window,cam,mousex,mousey,leftclick or enter)
            buttonStep(bEvils,popup,window,cam,mousex,mousey,leftclick or enter)
        if fShop:
            buttonStep(bShop,popup,window,cam,mousex,mousey,leftclick or enter)
        if fGatcha:
            buttonStep(bGatcha,popup,window,cam,mousex,mousey,leftclick or enter)
    
    if room==0: #ROOM0
        buttonStep(bPlay,popup,window,cam,mousex,mousey,leftclick or enter)
        buttonStep(bCredits,popup,window,cam,mousex,mousey,leftclick or enter)
        buttonStep(bQuit,popup,window,cam,mousex,mousey,leftclick or enter)
        
    elif room==1: #ROOM1
        buttonStep(bCampaign,popup,window,cam,mousex,mousey,leftclick or enter)
        
        if onlineEvents:
            buttonStep(bEvents,popup,window,cam,mousex,mousey,leftclick or enter)
        
    elif room==2: #ROOM2
        
        storyIndex,storyTilt,storyButtons=Room.room2(storyIndex,storyTilt,storyButtons,up,down,leftclick,enter,popup,mousex,mousey)
           
    elif room==3: #ROOM3
        
        levelTilt,levelIndex,levelButtons=Room.room3(levelTilt,levelIndex,levelButtons,left,right,popup,leftclick,enter,mousex,mousey)
            
    elif room==4: #ROOM4
        if popup==0:
            visual.drawInGameBackground(visualEffect,hp1,hp2)
            mon+=eff
            visual.drawMoney(level,mon)
            mon=visual.drawPortraits(loadout,mousex,mousey,leftclick,mon,research,keys)
            
            aimon1,aimon2,ai2choice=ai(level,aimon1,aimon2,evils,ai2choice)
            
            goods.sort(key=lambda unit: unit.Rect.y)
            
            evils.sort(key=lambda unit: unit.Rect.y)
            
            for unit in goods:
                hp2,aimon=unit.step(goods,evils,t2,hp2,aimon)
                
            for unit in evils:
                hp1,mon=unit.step(evils,goods,t1,hp1,mon)
                
            if  "boss" in level and bossTriggered==False and hp2<=level["hp"]*(level["boss"][0]/100):
                bossTriggered=True
                for i in range(len(goods)): goods[i].x+=300
                evils.append(Unit(pg.Rect(170,550-random.randint(0,20),150,150),1,stats[level["boss"][1]]))                
                
            if hp2<=0:
                popup=2
                dXp=xp
                
                newShop=0
                
                gauntlet=globals()[gauntletName]
                
                storyIndex=[i for i,x in enumerate(gauntlet) if level in x["levels"]][0]
                
                if not "id" in gauntlet[storyIndex]:
                    val=[gauntletName,storyIndex,gauntlet[storyIndex]["levels"].index(level)]
                else:
                    val=[gauntletName,gauntlet[storyIndex]["id"],gauntlet[storyIndex]["levels"].index(level)]
                    
                    
                newSlot=[0,0,0]
                newSlotIndex=None
                
                if val not in completed:
                    newCompletion=1
                    completed.append(val)
                    if any("limit" in item and item["limit"]==val for item in shop):
                        newShop=True
                    
                    xp+=level["xp"]
                    
                    if "slot" in level:
                        newSlot[level["slot"][0]]=level["slot"][1]
                        
                        slot[level["slot"][0]]+=level["slot"][1]
                    
                        newSlotIndex=level["slot"][0]
                else:
                    newCompletion=0
                    if "xp2" in level and ("xpChance" not in level or ("xpChance" in level and random.randint(1,100)<level["xpChance"])):
                        xp+=level["xp2"]
                    else:
                        xp+=100
                        
                    if "slot2" in level:
                        
                        if not "slotChance" in level or ("slotChance" in level and random.randint(1,100)<level["slotChance"]):
                            
                        
                            newSlot[level["slot2"][0]]=level["slot2"][1]

                            slot[level["slot2"][0]]+=level["slot2"][1]
                            
                            newSlotIndex=level["slot"][0]
                
                if "unlockFeature" in level:
                    newFeature=False
                    for feature in level["unlockFeature"]:
                        if feature=="loadout":
                            if fLoadout==False:
                                newFeature=True
                                fLoadout=True
                        if feature=="shop":
                            if fShop==False:
                                newFeature=True
                                fShop=True
                        if feature=="gatcha":
                            if fGatcha==False:
                                newFeature=True
                                fGatcha=True
                
                ppVictoryScreen=pgp.advanced.Popup(
                    rPopup, pgp.Surface.mergeSurface(
                        font2.render("You win!",True,"black"),
                        font2.render(f"+{xp-dXp}xp",True,"black"),
                        font2.render("A new Unit is Unlocked!", True, "black") if "unlockUnit" in level and level["unlockUnit"] not in goodlist else surf,
                        font2.render("A new Feature is Unlocked!", True, "black") if "unlockFeature" in level and newFeature else surf,
                        font2.render("There is something New in the Shop!", True, "black") if newShop else surf,
                        font2.render(f"+{newSlot[newSlotIndex]} {"Classic" if newSlotIndex==0 else "Advanced" if newSlotIndex==1 else "Event"} slot Tokens", True, "black") if newSlot!=[0,0,0] else surf
                    ),
                    buttons=[
                        pgp.advanced.Button(pg.Rect(510,650,700,200),"Ok",goto,bgColor="gray",fontName=sFont1Bold,fontSize=75,hoverEffect="popup",borderRadius=20,flags={"hoverSfx":sSfx1,"functionParameters":[3,["closePopup","keepIndex"]]})
                    ],
                    borderRadius=20
                )
                if "unlockUnit" in level and level["unlockUnit"] not in goodlist:
                    goodlist.append(level["unlockUnit"])
                    
                if "unlockLevel" in level:
                    if type(level["unlockLevel"][0])==list:
                        for stage in level["unlockLevel"]:
                            if stage not in stages:
                                stages.append(stage)
                    elif level["unlockLevel"] not in stages:
                        stages.append(level["unlockLevel"])
                
                if "trueEvils" not in level:
                    i="enemies"                   
                else:
                    i="trueEvils"
                
                for evil in level[i]:
                    if evil not in evillist:
                        evillist.append(evil)
                            
                
            if hp1<=0:
                popup=3
                ppLoseScreen=pgp.advanced.Popup(rPopup,
                                                font2.render("You Lose!",True,"black"),
                                                buttons=[
                                                    pgp.advanced.Button(pg.Rect(100,650,700,200),"Ok",goto,"lightgray",fontName=sFont1Bold,fontSize=75,hoverEffect="popup",borderRadius=20,flags={"hoverSfx":sSfx1,"functionParameters":[3,["closePopup","ignore"]]}),
                                                    pgp.advanced.Button(pg.Rect(900,650,700,200),"Try Again",goto,"lightgray",fontName=sFont1Bold,fontSize=75,hoverEffect="popup",borderRadius=20,flags={"hoverSfx":sSfx1,"functionParameters":[4,"closePopup"]})
                                                    ],
                                                borderRadius=20
                                                )
                
            
    elif room==5: #ROOM5
        equip,unitX,unitTilt,unitIndex=visual.drawLoadout(equip,goodlist,unitX,unitIndex,unitTilt,(left),(right),enter,keys,mousex,mousey,leftclick,rightclick,infomenu)
            
        buttonStep(bInfo,popup,window,cam,mousex,mousey,leftclick)
            
    elif room==6: #ROOM6
        visual.drawTitleShop(xp)
        x=shopX
        
        shopSize=-1
        for item in shop:
            if not "limit" in item or "limit" in item and item["limit"] in completed:
                shopSize+=1
        
        if shopTilt!=0:
            shopX-=40*pgp.pyplus.getState(shopTilt)
            shopTilt-=40*pgp.pyplus.getState(shopTilt)
        
        if (right) and shopTilt==0 and shopIndex<shopSize:
            shopTilt=400
            shopIndex+=1
            
        if (left) and shopTilt==0 and shopIndex!=0:
            shopTilt=-400
            shopIndex-=1
        
        pgp.draw.rect(window,cam,"yellow",pg.Rect(cx-190,135,380,910),5)
        for item in shop:
            if "limit" in item and item["limit"] not in completed:
                continue
            color=shopColor[item["type"]]
            
            pgp.draw.rect(window,cam,color[0],pg.Rect(x,140,370,900))
            pgp.draw.rect(window,cam,color[1],pg.Rect(x,140,370,100))
            pgp.draw.rect(window,cam,color[1],pg.Rect(x,600,370,100))
            
            rect=shopText[item["type"]].get_rect(center=[x+185,190])
            pgp.blit(window,cam,shopText[item["type"]],rect)
            
            if item["type"]=="unit":
                pgp.blit(window,cam,pg.transform.scale(img[item["index"]][1],[360,360]),x+5,240)
                txt=font2.render(stats[item["index"]]["name"],True,"white")
                rect=txt.get_rect(centerx=x+185,y=600)
                pgp.blit(window,cam,txt,rect)
                
                def func():
                    global xp
                    xp-=cost
                    goodlist.append(item["index"])
                    sfx3.play()
                
            if item["type"]=="upgrade":
                txt=font5.render(item["name"],True,"white")
                rect=txt.get_rect(centerx=x+185,y=610)
                pgp.blit(window,cam,txt,rect)
                
                def func():
                    global xp
                    xp-=cost
                    
                    sfx3.play()
                    
                    if item["name"]=="Efficiency":
                        global efficiency
                        efficiency+=1
                
                if item["name"]=="Efficiency":
                    upgrade=efficiency
                
                txt=font6.render(shopUpgradeSprite[upgrade-1],True,"white")
                rect=txt.get_rect(center=[x+185,420])
                pgp.blit(window,cam,txt,rect)
                
            if item["type"]=="currency":
                
                pgp.blit(window,cam,shopCurrencySprite[item["sprite"]],x+5,240)
                
                txt=font8.render(item["title"],True,"white")
                rect=txt.get_rect(centerx=x+185,centery=650)
                pgp.blit(window,cam,txt,rect)
                
                def func():
                    global xp
                    xp-=cost
                    
                    sfx3.play()
                    
                    if "index" not in item:
                        globals()[item["name"]]+=item["quantity"]
                        
                    else:
                        globals()[item["name"]][item["index"]]+=item["quantity"]
                    
                
            if item["type"]!="upgrade":
                cost=item["cost"]
            else:
                cost=int(item["cost"]/1.2*(upgrade)*1.2)
            if len(str(cost))<5:
                txt=font2.render(f"{cost}xp",True,"white")
            else:
                txt=font5.render(f"{cost}xp",True,"white")
            rect=txt.get_rect(centerx=x+185,centery=735)
            pgp.blit(window,cam,txt,rect)
            
            
            rect=pg.Rect(0,850,300,150)
            rect.centerx=x+185
            
            
            if (item["type"]=="unit" and item["index"] in goodlist) or (item["type"]=="upgrade" and upgrade==item["cap"]):
                b=pgp.advanced.Button(rect,"Sold Out",lambda: None,bgColor="gray",fontName=sFont1Bold,fontSize=60,borderRadius=20)
            else:
                if cost<=xp:
                    b=pgp.advanced.Button(rect,"BUY",func,fontName=sFont1Bold,fontSize=100,borderRadius=20)
                else:
                    b=pgp.advanced.Button(rect,"BUY",lambda: None,bgColor="gray",fontName=sFont1Bold,fontSize=100,borderRadius=20)
            buttonStep(b,popup,window,cam,mousex,mousey,leftclick)
            
            pgp.draw.line(window,cam,color[2],[x,240],[x+370,240],5)
            pgp.draw.line(window,cam,color[2],[x,600],[x+370,600],5)
            pgp.draw.line(window,cam,color[2],[x,700],[x+370,700],5)
            pgp.draw.rect(window,cam,color[2],pg.Rect(x,140,370,900),5)
            
            
            x+=400
            
    elif room==7: #ROOM7
        visual.drawTitleCredits()
        
        pgp.blit(window,cam,tCredits1,50,150)
        linkStep(lCredits1,popup,window,cam,mousex,mousey,leftclick)
        linkStep(lCredits2,popup,window,cam,mousex,mousey,leftclick)
            
        pgp.blit(window,cam,tCredits2,50,300)
        linkStep(lCredits3,popup,window,cam,mousex,mousey,leftclick)
        linkStep(lCredits4,popup,window,cam,mousex,mousey,leftclick)
        linkStep(lCredits5,popup,window,cam,mousex,mousey,leftclick)
            
    elif room==8: #ROOM8
        visual.drawTitleEvils()
        evil=evillist[evilIndex]
        evilAnimTick+=1
        if evilAnimTick==12:
            evilAnimTick=0
            evilAnimFrame+=1
            if evilAnimFrame>len(img[evil][0])-1:
                evilAnimFrame=0
        
        if (left) and evilIndex>0:
            evilIndex-=1
            sfx1.play()
            
        if (right) and evilIndex<len(evillist)-1:
            evilIndex+=1
            sfx1.play()
            
        buttonStep(bInfo,popup,window,cam,mousex,mousey,leftclick)
        
        
        if len(img[evil][0])<evilAnimFrame+1:
            evilAnimFrame=0
        unitsurf=pg.transform.flip(pg.transform.scale(img[evil][0][evilAnimFrame],(img[evil][0][0].get_size()[0]*3,img[evil][0][0].get_size()[1]*3)),1,0)
        
        rect=surf.get_rect(centerx=cx,bottom=800)
        if "x" in stats[evil]["p"]:
            rect.x-=stats[evil]["p"]["x"]*3/2
        if "y" in stats[evil]["p"]:
            rect.y+=stats[evil]["p"]["y"]*3/2
        
        pgp.blit(window,cam,unitsurf,rect)
        
        if infomenu:
            visual.drawInfoBox()
            visual.drawInfo(evil)
        
    elif room==9: #ROOM9
        visual.drawTitleSlot()
        
        buttonStep(bGatcha0,popup,window,cam,mousex,mousey,leftclick)
        buttonStep(bGatcha1,popup,window,cam,mousex,mousey,leftclick)
        if onlineGatcha:
            buttonStep(bGatcha2,popup,window,cam,mousex,mousey,leftclick)
            
        pgp.draw.rect(window,cam,"white",rGatcha1,border_radius=20)
        pgp.draw.rect(window,cam,"black",rGatcha1,5,border_radius=20)
        
        if gatchaSlot==0:
            pgp.blit(window,cam,tSlot1,rSlot1)
            pgp.blit(window,cam,font2.render(str(slot[0]),True,"black"),xSlot1,310)
            
            if slot[0]<1:
                bGatcha3.bgColor="gray"
            else:
                bGatcha3.bgColor="red"
                
            if slot[0]<10:
                bGatcha4.bgColor="gray"
            else:
                bGatcha4.bgColor="red"
                
            pgp.draw.rect(window,cam,gatchaBanner[0][0],rGatchaBanner)
            
            pgp.blit(window,cam,pg.transform.scale(pg.transform.flip(img[gatchaBanner[0][1][0]][1],True,False),[300,300]),35,420)
            pgp.blit(window,cam,pg.transform.scale(img[gatchaBanner[0][1][1]][1],[300,300]),1585,420)
            
            pgp.blit(window,cam,tSlot4,rSlot4)
            
        if gatchaSlot==1:
            pgp.blit(window,cam,tSlot2,rSlot2)
            pgp.blit(window,cam,font2.render(str(slot[1]),True,"black"),xSlot2,310)
            
            if slot[1]<1:
                bGatcha3.bgColor="gray"
            else:
                bGatcha3.bgColor="red"
            
            if slot[1]<10:
                bGatcha4.bgColor="gray"
            else:
                bGatcha4.bgColor="red"
    
            pgp.draw.rect(window,cam,gatchaBanner[1][0],rGatchaBanner)
            
            pgp.blit(window,cam,pg.transform.scale(pg.transform.flip(img[gatchaBanner[1][1][0]][1],True,False),[300,300]),35,420)
            pgp.blit(window,cam,pg.transform.scale(img[gatchaBanner[1][1][1]][1],[300,300]),1585,420)

            pgp.blit(window,cam,tSlot5,rSlot5)
            
        if gatchaSlot==2:
            pgp.blit(window,cam,tSlot3,rSlot3)
            pgp.blit(window,cam,font2.render(str(slot[2]),True,"black"),xSlot3,310)
            
            if slot[2]<1:
                bGatcha3.bgColor="gray"
            else:
                bGatcha3.bgColor="red"
                
            if slot[2]<10:
                bGatcha4.bgColor="gray"
            else:
                bGatcha4.bgColor="red"
                
            pgp.draw.rect(window,cam,onlineGatchaBanner[0],rGatchaBanner)
            
            pgp.blit(window,cam,pg.transform.scale(pg.transform.flip(img[onlineGatchaBanner[1][0]][1],True,False),[300,300]),35,420)
            pgp.blit(window,cam,pg.transform.scale(img[onlineGatchaBanner[1][1]][1],[300,300]),1585,420)

            pgp.blit(window,cam,tSlot6,rSlot6)
            
        buttonStep(bGatcha3,popup,window,cam,mousex,mousey,leftclick or enter)
        buttonStep(bGatcha4,popup,window,cam,mousex,mousey,leftclick or enter)
        
        pgp.draw.rect(window,cam,"black",rGatchaBanner,5)
        
    elif room==10: #ROOM10
        pass
        
    else: #ROOMnone
        window.fill("black")
        pgp.blit(window,cam,tOOB,rtOOB)
        
        
    
        
    if popup==0:
        blittedDark=0
       
        if slotRemaining!=[]:
            sfx8.play()
            
            ppSlot=pgp.advanced.Popup(rPopup,pgp.Surface.mergeSurface(
                tSlot7,
                pg.transform.scale(img[slotRemaining[0]][0][0],[360,360]),
                font2.render(stats[slotRemaining[0]]["name"],True,"black")
            ),
                buttons=[
                    pgp.advanced.Button(pg.Rect(510,650,700,200),"Ok",closePopup,"lightgray",fontName=sFont1Bold,fontSize=100,hoverEffect="popup",borderRadius=20,flags={"hoverSfx":sSfx1,"clickSfx":sSfx2})
                ],
                borderRadius=20,
                flags={"hoverSfx":sSfx1}
            )
            slotRemaining.pop(0)
            popup=6
        
    if popup!=0 and (not blittedDark or not room==4):
        pgp.blit(window,cam,darkSurf,0,0)
        blittedDark=1
    if popup==1:
        ppQuit.step(window,cam,mousex,mousey,leftclick)
    if popup==2:
        ppVictoryScreen.step(window,cam,mousex,mousey,leftclick)
    if popup==3:
        ppLoseScreen.step(window,cam,mousex,mousey,leftclick)
    if popup==4:
        ppPause.step(window,cam,mousex,mousey,leftclick)
    if popup==5:
        ppNewGame.step(window,cam,mousex,mousey,leftclick)
    if popup==6:
        ppSlot.step(window,cam,mousey,mousey,leftclick)
    if popup=="online":
        ppOnline.step(window,cam,mousex,mousey,leftclick)
        
    if popup==-1:
        pgp.draw.rect(window,cam,(0,200,50),rDebug1)
        pgp.draw.rect(window,cam,"white",rDebug1,5)
        pgp.blit(window,cam,tDebug1,0,0)
        
        bDebugClose.step(window,cam,mousex,mousey,leftclick)
        
        if tbDebug.step(events,surf=window,cam=cam):
            
            if tbDebug.text.startswith("!") or tbDebug.text.startswith("$"):
                debugOutMode=1
                if tbDebug.text.startswith("$"):
                    turnInt=True
                else:
                    turnInt=False
                    
                tbDebug.text=tbDebug.text[1:]
                    
                parameters=tbDebug.text.split("/")
                _function=parameters[0]
                parameters=parameters[1:]
                    
                if _function=="breakpoint":
                    breakpoint()
                    
                if turnInt:
                    for i,parameter in enumerate(parameters):
                        try:
                            parameters[i]=int(parameter)
                        except:
                            pass
                    
                debugIn=[_function,parameters]
                    
            else:
                debugOutMode=0
                debugIn=tbDebug.text
                    
            tbDebug.text=""
        
        try:
        
            if debugOutMode==0:
                debugText=str(globals()[debugIn])
            if debugOutMode==1:
                debugText=str(globals()[debugIn[0]](*debugIn[1]))
            
        except Exception as e:
            debugText=f"ERROR {type(e).__name__} {e}"
            
        debugSurf=font2.render(debugText,True,"red" if debugText=="Variable not found" else "white")
        pgp.blit(window,cam,debugSurf,200,850)
        
    
    pg.display.update()
    clock.tick(60)
saveData()
print("Goodbye")
pg.quit()