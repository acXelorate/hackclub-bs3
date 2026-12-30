from consts import *

sFont1Bold="./ASSETS/fontBold.ttf"
sFont1="./ASSETS/font.ttf"

font1=pg.font.Font(sFont1,100)
font2=pg.font.Font(sFont1,75)
font3=pg.font.Font(sFont1,30)
font4=pg.font.Font(sFont1,50)
font5=pg.font.Font(sFont1,60)
font6=pg.font.Font(sFont1,200)
font7=pg.font.Font(sFont1,175)
font8=pg.font.Font(sFont1,45)

tTitle=font1.render("BATTLE STICKS",True,"white")
rtTitle=tTitle.get_rect(centerx=cx,y=10)

tTitle2=font2.render("remastered",True,"white")
rtTitle2=tTitle2.get_rect(centerx=cx,y=110)

tTitle3=font5.render("OFFLINE MODE",True,"red")
rtTitle3=tTitle3.get_rect(centerx=cx,y=185)

tTitleShop=font1.render("The Shop",True,"white")
rtTitleShop=tTitleShop.get_rect(centerx=cx,y=10)

tTitleCredits=font1.render("Credits",True,"white")
rtTitleCredits=tTitleCredits.get_rect(centerx=cx,y=10)

tCredits1=font5.render("Battle Sticks Remastered made by acXelorate",True,"black")

tTitleEvils=font1.render("Evils",True,"white")
rTitleEvils=tTitleEvils.get_rect(centerx=cx,y=10)

tTitleSlot=font1.render("Slot",True,"white")
rTitleSlot=tTitleSlot.get_rect(centerx=cx,y=10)

tSlot1=font2.render("Classic Slot Tokens:",True,"black")
rSlot1=tSlot1.get_rect(x=40,y=310)
xSlot1=rSlot1.right

tSlot2=font2.render("Advanced Slot Tokens:",True,"black")
rSlot2=tSlot2.get_rect(x=40,y=310)
xSlot2=rSlot2.right

tSlot4=font7.render("CLASSIC",True,"white")
rSlot4=tSlot4.get_rect(centerx=960,centery=570)

tSlot5=font7.render("ADVANCED",True,"white")
rSlot5=tSlot5.get_rect(centerx=960,centery=570)

tSlot7=font1.render("YOU GOT",True,"black")

slDiscord="discord.gg/5mAPRvebmr"
lCredits1=pgp.advanced.Link("Discord",[60,220],slDiscord,font5,[0,0,150],[150,150,200],[0,0,255],10)
lCredits2=pgp.advanced.Link("GitHub",[350,220],"github.com/acXelorate",font5,[0,0,150],[150,150,200],[0,0,255],10)

tCredits2=font5.render("Song Credits:",True,"black")
lCredits3=pgp.advanced.Link("Main Menu",[50,370],"youtube.com/watch?v=yYzd3MRnbz0",font5,[0,0,150],[150,150,200],[0,0,255],10)
lCredits4=pgp.advanced.Link("Battle 1",[50,440],"pixabay.com/music/eccentric-quirky-curious-circuits-playful-electronic-music-411246",font5,[0,0,150],[150,150,200],[0,0,255],10)
lCredits5=pgp.advanced.Link("Battle 2",[50,510],"pixabay.com/music/upbeat-the-breakdancing-pixel-293049",font5,[0,0,150],[150,150,200],[0,0,255],10)

tOOB=font1.render("OUT OF BOUNDS",True,"white")
rtOOB=tOOB.get_rect(centerx=cx,centery=cy)

tDebug1=font1.render("DEBUG MODE",True,"white")
rDebug1=tDebug1.get_rect(x=0,y=0)



sSfx1="./ASSETS/sfx-1-click.ogg"
sSfx2="./ASSETS/sfx-2-select.ogg"
sSfx3="./ASSETS/sfx-3-buy.ogg"
sSfx4="./ASSETS/sfx-4-hit1.ogg"
sSfx5="./ASSETS/sfx-5-hit2.ogg"
sSfx6="./ASSETS/sfx-6-tHit1.ogg"
sSfx7="./ASSETS/sfx-7-tHit2.ogg"
sSfx8="./ASSETS/sfx-8-reward.mp3"

sfx1=pg.mixer.Sound(sSfx1)
sfx3=pg.mixer.Sound(sSfx3)
sfx8=pg.mixer.Sound(sSfx8)

sSong1="./ASSETS/song1-mainMenu.ogg"
sSong2="./ASSETS/song2-battle1.ogg"

hitSfx=[sSfx4,sSfx5]
hitSfx=[pg.mixer.Sound(i) for i in hitSfx]
for sfx in hitSfx: sfx.set_volume(0.3)

tHitSfx=[sSfx6,sSfx7]
tHitSfx=[pg.mixer.Sound(i) for i in tHitSfx]
for sfx in tHitSfx: sfx.set_volume(0.3)