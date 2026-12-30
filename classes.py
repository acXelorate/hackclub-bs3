from consts import *
from text import *

unitAbilities=[
    "knockback",
    "strong",
    "slow"
]

class Unit:
    def __init__(self,rect:pg.Rect,side,stats):
        """Side is -1 (good) and 1 (evil)"""
        self.stats=stats
        s=stats
        self.Rect=rect
        
        self.RECT=rect
        self.X=rect.x
        
        self.side=side
        
        self.sprite=s["sprite"]
        self.range=s["range"]
        
        self.MSPEED=s["mspeed"]*self.side
        self.mspeed=self.MSPEED
        
        self.aspeed=s["aspeed"]
        self.dmg=s["dmg"]
        self.hp=s["hp"]
        self.kb=s["kb"]
        self.p=s["p"]
        
        self.status={}
        
        p=self.p
        
        if "pierce" not in p:
            self.pierce=1
        else:
            self.pierce=p["pierce"]
            
        if "x" not in p:
            self.xOffset=0
        else:
            self.xOffset=p["x"]
            
        if "y" not in p:
            self.yOffset=0
        else:
            self.yOffset=p["y"]
            
        if "fps" not in p:
            self.fps=5
        else:
            self.fps=p["fps"]
            
        if "traits" not in p:
            self.traits=[None]
        else:
            self.traits=p["traits"]
        
        if "spell" not in p:
            self.spell=False
        else:
            self.spell=True
            
        if "target" not in p:
            self.target=True
        else:
            self.target=p["target"]
            
        if "knockback" not in p:
            self.eKnockback=False
        else:
            self.eKnockback=True
            self.eKnockbackChance=p["knockback"]["chance"]
            self.eKnockbackDistance=p["knockback"]["distance"]
        
        if "slow" not in p:
            self.eSlow=False
        else:
            self.eSlow=True
            self.eSlowChance=p["slow"]["chance"]
            self.eSlowTick=p["slow"]["tick"]
        
        if "strong" not in p:
            self.eStrong=False
        else:
            self.eStrong=True
            
        if "kamikaze" not in p:
            self.kamikaze=False
        else:
            self.kamikaze=True
            self.willKamikaze=False
            
        if "antiTower" in p:
            if p["antiTower"]==False:
                self.towerDmgMultiplier=0.1
            else:
                self.towerDmgMultiplier=2
        else:
            self.towerDmgMultiplier=1
        
        self.atick=0
        self.state=0 #0 is move, 1 is charge, 2 is attack, 3 is kb
        self.animtick=0
        self.animframe=0
        
        self.animmoveclamp=[0,2] if "animmoveclamp" not in self.p else self.p["animmoveclamp"]
        self.animchargeclamp=[3,3]if "animchargeclamp" not in self.p else self.p["animchargeclamp"]
        self.animattackclamp=[4,4]if "animattackclamp" not in self.p else self.p["animattackclamp"]
        
        
        self.cash=50
        
        if self.side==1:
            new=[]
            for sprite in self.sprite:
                new.append(pg.transform.flip(sprite,1,0))
                
            self.sprite=new
        
    @property
    def x(self):
        return self.X
    
    @x.setter
    def x(self,val):
        self.X=val
        
    @property
    def Rect(self):
        return pg.Rect(round(self.X),self.RECT.y,self.RECT.w,self.RECT.h)
    
    @Rect.setter
    def Rect(self,val):
        self.X=val.x
        
    def print(self,val):
        if self.side==-1:
            print(val)
        
    def draw(self):
        #pgp.draw.rect(window,cam,self.sprite,self.Rect,gui=False)
        if self.animtick==60//self.fps:
            self.animtick=0
            if self.state==0:
                self.animframe+=1
                if not self.animmoveclamp[0]<=self.animframe<=self.animmoveclamp[1]:
                    self.animframe=self.animmoveclamp[0]
                
            if self.state==1:
                self.animframe+=1
                if not self.animchargeclamp[0]<=self.animframe<=self.animchargeclamp[1]:
                    self.animframe=self.animchargeclamp[0]
                    
            if self.state==2:
                
                self.animframe+=1
                if not self.animattackclamp[0]<=self.animframe<=self.animattackclamp[1]:
                    
                    if self.animframe>self.animattackclamp[1]:
                        
                        self.animtick=0
                        self.animframe=self.animattackclamp[0]
                        
                        if not self.spell:
                            self.state=0
                    
                    
                    self.animframe=self.animattackclamp[0]
                    
                    
                    
        else: self.animtick+=1
        
        drawrect=self.sprite[0].get_rect(centerx=self.Rect.centerx,centery=self.Rect.centery)
        drawrect.x-=self.xOffset/2*self.side
        drawrect.y+=self.yOffset/2
        #pgp.draw.rect(window,cam,"black",self.Rect,5)
        
        shadowrect=pg.Rect(0,0,100,20)
        shadowrect.centery=self.Rect.bottom
        shadowrect.centerx=self.Rect.centerx
        
        pgp.blit(window,cam,shadowSurf,shadowrect)
        pgp.blit(window,cam,self.sprite[self.animframe],drawrect,gui=False)
        
        rangerect=pg.Rect(0,self.Rect.y,self.range,50)
        rangerect.centerx=self.Rect.centerx
        rangerect.x+=self.side*self.Rect.w//2
        rangerect.x-=self.side*self.xOffset//2
        #pgp.draw.rect(window,cam,"red",rangerect,5)
        
        
        
    def move(self):
        if self.state==0 or self.spell:
            self.x+=self.mspeed
    
    def hit(self, enemyrects, rangerect, enemy, towerRect, towerHp):
        """RETURNS towerHp"""
        self.atick=0
        self.state=2
        
        if self.kamikaze:
            self.willKamikaze=True
        
        if not self.spell:
            self.animframe=self.animattackclamp[0]
            self.animtick=0
            
        hits=self.pierce
        gothit=0
        
        r=random.randint(1,100)
        
        eWillKnockback=False
        if self.eKnockback:
            if r<=self.eKnockbackChance:
                eWillKnockback=True
            
        eWillSlow=False
        if self.eSlow:
            if r<=self.eSlowChance:
                eWillSlow=True
        
        for i,rect in enumerate(enemyrects):
            if rangerect.colliderect(rect):
                dmg=self.dmg

                if self.target is True or any(target in enemy[i].traits for target in self.target):
                    
                    if eWillKnockback:
                        enemy[i].x+=self.eKnockbackDistance*self.side
                        enemy[i].state=0
                        enemy[i].animframe=enemy[i].animmoveclamp[0]
                        enemy[i].animtick=0
                        enemy[i].atick=0
                            
                    if eWillSlow:
                        if "slow" not in enemy[i].status or ("slow" in enemy[i].status and enemy[i].status["slow"]["tick"]<self.eSlowTick):
                            enemy[i].status["slow"]={"tick":self.eSlowTick}
                            
                    if self.eStrong:
                        dmg*=2
                
                if enemy[i].target is True or any(target in self.traits for target in enemy[i].target):
                    if enemy[i].eStrong:
                        dmg/=2
                
                enemy[i].hp-=dmg
                
                hits-=1
                gothit+=1
                if hits==0:
                    break

        if hits!=0 and not self.spell:
            if rangerect.colliderect(towerRect):
                towerHp-=round(self.dmg*self.towerDmgMultiplier)
                gothit=0
                random.seed()
                random.choice(tHitSfx).play()

        if gothit>0:
            random.seed()
            random.choice(hitSfx).play()
            
        return towerHp
    
    def attack(self,enemy,towerRect,towerHp):
        enemy=enemy.copy()
        enemy.sort(key=lambda unit: unit.Rect.x)
        if self.side==-1:
            enemy.reverse()
        enemyrects=[i.Rect for i in enemy]
        rangerect=pg.Rect(0,self.Rect.y,self.range,50)
        rangerect.centerx=self.Rect.centerx
        rangerect.x+=self.side*self.Rect.w//2
        rangerect.x-=self.side*self.xOffset//2
        
        if not self.spell:
        
            if self.state == 0:
                
                collision=rangerect.collidelist(enemyrects)
                
                if collision!=-1 or rangerect.colliderect(towerRect):
                    self.state=1
                
                    
            elif self.state==1:
                
                if self.atick==self.aspeed:
                    towerHp=self.hit(enemyrects,rangerect,enemy,towerRect,towerHp)
                    
                else:
                    self.atick+=1
            
            
            
            #elif self.state==2: #TODO
            
        else:
            towerHp=self.hit(enemyrects,rangerect,enemy,towerRect,towerHp)
            
        return towerHp
            
    def die(self,army:list,mon):
        
        if "slow" in self.status:
            self.status["slow"]["tick"]-=1
            if self.status["slow"]["tick"]==0:
                self.status.pop("slow")
                self.mspeed=self.MSPEED
            else:
                self.mspeed=self.MSPEED/100
        
        if self.hp<=0:
            army.remove(self)
            mon+=self.cash
            
        if self.kamikaze:
            if self.willKamikaze and self.state!=2:
                army.remove(self)
            
        if self.spell:
            if self.side==-1 and self.Rect.right<0: army.remove(self)
            if self.side==1  and self.Rect.x<1920 : army.remove(self)
            
        return mon
        
    def step(self,army,enemy,towerRect,towerHp,mon):
        """Returns tower hp,mon"""
        hp=self.attack(enemy,towerRect,towerHp)
        self.move()
        self.draw()
        self.die(army,mon)
        return hp,mon