from consts import *
from functions import *

class Room:
    @staticmethod
    def room2(storyIndex,storyTilt,storyButtons,up,down,leftclick,enter,popup,mousex,mousey):
        """Returns storyindex, storytilt, storyButtons"""
        if storyTilt==0:
            if up and storyIndex!=0:
                storyIndex-=1
                storyTilt=-400

            elif down and storyIndex<len(storyButtons)-1:
                storyIndex+=1
                storyTilt=400

        else:
            for button in storyButtons:
                button.Rect.y-=20*pgp.pyplus.getState(storyTilt)
            storyTilt-=20*pgp.pyplus.getState(storyTilt)

        for button in storyButtons:
            if button.Rect.y>=250:
                buttonStep(button,popup,window,cam,mousex,mousey,leftclick or enter)

        return storyIndex,storyTilt,storyButtons
    
    @staticmethod
    def room3(levelTilt,levelIndex,levelButtons,left,right,popup,leftclick,enter,mousex,mousey):
        """Returns levelTilt, levelIndex, levelButtons"""
        if levelTilt==0:
            if (left) and levelIndex!=0:
                levelIndex-=1
                levelTilt=-700

            elif (right) and levelIndex<len(levelButtons)-1:
                levelIndex+=1
                levelTilt=700

        else:
            for button in levelButtons:
                button.Rect.x-=35*pgp.pyplus.getState(levelTilt)
            levelTilt-=35*pgp.pyplus.getState(levelTilt)

        for button in levelButtons:
            buttonStep(button,popup,window,cam,mousex,mousey,leftclick or enter)
            
        return levelTilt,levelIndex,levelButtons