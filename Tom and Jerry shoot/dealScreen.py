import time
import cv2
import cv2 as cv
import numpy
import numpy as np
def split(x,y,w,h,image):
    v = image[y:y+h,x:x+w]
    return v
def draw_square(counters,image):
    """转化彩色图查看边框"""
    color_bg = cv.cvtColor(image, cv.COLOR_GRAY2BGR)
    for counter in counters:
        x, y, w, h = cv.boundingRect(counter)  # 获取边框
        cv.rectangle(image, (x, y), (x + w, y + h), (0, 255, 0), 2) # draw

    cv.imshow('im_dst', color_bg)
    cv.waitKey(0)
def show_screenshot(img):
    cv.imshow('screenshot', img)
    cv.waitKey(0)


def optimize_red_channel_processing(img):
    """把图像转为二值图"""
    c = img.copy()
    # 一次性清零蓝色和绿色通道
    c[:, :, 0] = 0
    c[:, :, 1] = 0
    red_channel = c[:, :, 2]  # 红色通道
    # 创建掩码：不在210-220范围内的像素设为0，在范围内的设为255
    mask = (red_channel > 210) & (red_channel < 220)
    return np.where(mask, np.uint8(255), np.uint8(0))
def showAndDeal(img):
    d = optimize_red_channel_processing(img)
    # cv.imwrite('screenshotBinary.png', d)
    d = cv.erode(d,np.ones((3,3),dtype=np.uint8),iterations=1)
    d = cv.dilate(d,np.ones((5,5),np.uint8),iterations=3)
    # cv.imwrite('temp.jpg',d)
    counters,h = cv.findContours(d,cv.RETR_EXTERNAL,cv.CHAIN_APPROX_SIMPLE)
    results = []
    for p in counters:
        x,y,w,h = cv2.boundingRect(p)
        if 40<w<100 and 40<h<100 and abs(w-h)<5: # 把大小符合的边缘进行处理，因为目标是圆形所以w和h差值不大
            # 要根据你的分辨率决定w和h的范围

            split_img = split(x, y, w, h, d)
            # cv.imwrite(f'after/screenshot_{x}.jpg',split_img)

            if spiltDeal(split_img)>250000:
                results.append((int(x + w / 2), int(y + h / 2),time.time()))
                cv.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 2)

    # cv.imwrite('result.png',img)
    return results,img

def spiltDeal(img:numpy.array):
    h, w = img.shape[:2]

    # 预计算常量
    center_x, center_y = w / 2, h / 2
    l_max = center_x ** 2 + center_y ** 2

    # 使用ogrid避免创建完整网格（节省内存）
    y_coords, x_coords = np.ogrid[0:h, 0:w]

    # 向量化计算
    dx = center_x - x_coords
    dy = center_y - y_coords
    weight_matrix = 1 - (dx ** 2 + dy ** 2) / l_max

    # 矩阵乘法计算最终结果
    result = np.sum(weight_matrix * img)
    return result
if __name__ == '__main__':
    img = cv.imread('../screenshot.png')
    _,v = showAndDeal(img)
    cv.imwrite('../screenshotAfter.png', v)


