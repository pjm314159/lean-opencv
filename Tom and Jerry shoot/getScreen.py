import cv2
import pyautogui
import pygetwindow as gw
from adbutils import adb
import time
import numpy as np
from dealScreen import showAndDeal
def adbFunc():
    """测速截图速率"""
    adb.connect('localhost:16384',timeout=10)
    mumu = adb.device_list()[0]
    s = time.time()
    screens = []
    for i in range(60):
        screens.append((mumu.screenshot(),time.time()))
    print((time.time() - s)/60)
class mumuWidow:
    def __init__(self):
        pass
    def active(self):
        mumu = gw.getWindowsWithTitle("MuMu模拟器12")[0]
        mumu.activate()
        time.sleep(1)
        return mumu
    def main(self):
        # mumu = self.active()
        adb.connect('localhost:16384', timeout=10)
        mumu = adb.device_list()[0]
        v = []
        c = 0
        start = time.time()
        while True:
            # shot = self.PILToCv(pyautogui.screenshot(region=(mumu.left, mumu.top, mumu.right, mumu.bottom)))
            c += 1
            shot = self.PILToCv(mumu.screenshot())
            result,afterShot = showAndDeal(shot)
            v.append(result)
            cv2.imshow('Frame', afterShot)
            # 按 'q' 键退出循环
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
        cv2.destroyAllWindows()
        print((time.time() - start)/c)
    def PILToCv(self,img):
        p = np.array(img)
        return cv2.cvtColor(p,cv2.COLOR_RGB2BGR)

def windowFunc():
    mumu = gw.getWindowsWithTitle("MuMu模拟器12")[0]
    mumu.activate()
    time.sleep(1)
    print(mumu.top, mumu.left, mumu.bottom, mumu.right)
    result = []
    for i in range(60):
        result.append(time.time())
        pyautogui.screenshot(region=(mumu.left, mumu.top, mumu.right, mumu.bottom))
if __name__ == '__main__':
    a = mumuWidow()
    a.main()
    # adbFunc()