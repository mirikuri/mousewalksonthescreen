import pyautogui 
import pyautogui as pg
import time

screenWidth, screenHeight = pg.size()
x, y = 100, 100
dx, dy = 5, 5
try:
    while True:
        pg.moveTo(x,y,0.1)
        x += dx
        y += dy

        if x <= 0 or x >= screenWidth - 1:
            dx = -dx
        if y <= 0 or y >= screenHeight - 1:
            dy = -dy

        time.sleep(0.01)
except KeyboardInterrupt:
    print("астановлен")