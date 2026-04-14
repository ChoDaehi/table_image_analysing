import cv2
import numpy as np
img = cv2.imread("表画像サンプル_高画質.png")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
cv2.imwrite("表画像サンプル_mod.png", gray)
gray2 = cv2.bitwise_not(gray)
cv2.imwrite("表画像サンプル_mod2.png", gray2)
lines = cv2.HoughLinesP(gray2, rho=1, theta=np.pi/360, threshold=80, minLineLength=200, maxLineGap=5)
print(lines)
x1_list = []
x2_list = []
y1_list = []
y2_list = []
for line in lines:
    x1, y1, x2, y2 = line[0]
    x1_list.append(x1)
    x2_list.append(x2)
    y1_list.append(y1)
    y2_list.append(y2)
    # 赤線を引く
    red_line_img = cv2.line(img, (x1,y1), (x2,y2), (255,0,255), 3)
    cv2.imwrite("表画像サンプル_mod3.png", red_line_img)

x1_list_sorted = sorted(list(set(x1_list)))
x2_list_sorted = sorted(list(set(x2_list)))
y1_list_sorted = sorted(list(set(y1_list)))
y2_list_sorted = sorted(list(set(y2_list)))

# 連続する座標を除去
tmp_list = []
for i,y2 in enumerate(y2_list_sorted):
    if i == 0:
        tmp_list.append(y2)
    elif y2_list_sorted[i-1] - y2 < -1:
        tmp_list.append(y2)
    else:
        continue
y2_list_sorted = tmp_list

# 矩形表示、カット画像生成
cut_img_list = []
for i, y2 in enumerate(y2_list_sorted):
    # 赤線を引く
    if i < len(y2_list_sorted) -1 :
        if i % 2 == 0: color = (0,128,0)
        else:
            color = (0,0,255)
            #continue
        red_line_img = cv2.rectangle(img, (x1_list_sorted[0],y2), (x2_list_sorted[-1],y2_list_sorted[i+1]), color, 3)
        cut_img = img[y2:y2_list_sorted[i+1],x1_list_sorted[0]: x2_list_sorted[-1]]
    cv2.imwrite("表画像サンプル_mod4.png", red_line_img)
    cut_img_filename = f'表画像サンプル_cut{i}.png'
    cv2.imwrite(cut_img_filename, cut_img)
    cut_img_list.append(cut_img_filename)
print('done')

#見出し画像連結
for i, cut_img in enumerate(cut_img_list[1:]):
    column_img = cv2.imread('表画像サンプル_cut0.png')
    row_img = cv2.imread(cut_img)
    cut_img_with_columns = cv2.vconcat([column_img,row_img])
    cv2.imwrite(f'表画像サンプル_cut_with_column{i}.png',cut_img_with_columns)