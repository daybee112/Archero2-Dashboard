import json, numpy as np, cv2
from PIL import Image
SRC='/home/claude/vids/runeshots/'
CW,CH=216,226   # canonical crop; body (196 wide) starts at x=10, top at y=4
S=196/294
def grid_canon(a,r):
    x,y,w,h=r['x'],r['y'],r['w'],r['h']; cx=x+w//2
    pad=np.pad(a,((0,40),(40,40),(0,0)),mode='edge')
    return pad[y-4:y-4+CH, cx-108+40:cx+108+40].copy()
def popup_canon(a):
    x0=590-108/S; y0=860-4/S
    M=np.float32([[S,0,-x0*S],[0,S,-y0*S]])
    return cv2.warpAffine(a,M,(CW,CH),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE)
