"""Day 2：摄像头 + YOLO，让画面里的物体被框出来。
用法：PyCharm 里右键 Run（模型 yolo11n.pt 已放在项目里）。
退出：点一下画面窗口，按英文 q 键。

流水线第二环：OpenCV 取画面 → YOLO 找目标。
重点看「算中心点」那几行——目标在左还是在右，
就是以后告诉小车"左转/右转"的依据。

提示：CPU 跑 YOLO 每秒只有几帧，画面有点卡是正常的。
"""

import cv2
from ultralytics import YOLO


def main():
    model = YOLO("yolo11n.pt")  # 加载已下载好的模型
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("摄像头打不开：检查是否被占用，或把 0 改成 1")
        return

    print("YOLO 已就位，拿个杯子/手机对着摄像头试试，按 q 退出")

    while True:
        ok, frame = cap.read()
        if not ok:
            break

        h, w = frame.shape[:2]
        mid_x = w // 2  # 画面中线：判断目标偏左还是偏右的基准

        # YOLO 检测：verbose=False 不让它刷屏
        results = model(frame, verbose=False)

        for box in results[0].boxes:
            x1, y1, x2, y2 = box.xyxy[0].tolist()  # 框的左上/右下坐标
            conf = float(box.conf[0])              # 把握有多大（0~1）
            cls_id = int(box.cls[0])               # 类别编号
            name = model.names[cls_id]             # 类别名字，如 cup

            if conf < 0.5:  # 把握不足五成的不显示
                continue

            # 算目标中心点，判断它在画面哪一侧
            cx = int((x1 + x2) / 2)
            if cx < mid_x - 40:
                side = "LEFT"
            elif cx > mid_x + 40:
                side = "RIGHT"
            else:
                side = "CENTER"

            # 画框 + 标注「名字 把握 方位」
            cv2.rectangle(frame, (int(x1), int(y1)), (int(x2), int(y2)),
                          (0, 255, 0), 2)
            label = f"{name} {conf:.2f} {side}"
            cv2.putText(frame, label, (int(x1), int(y1) - 8),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

        # 画一条中线，方便直观理解 LEFT/CENTER/RIGHT
        cv2.line(frame, (mid_x, 0), (mid_x, h), (255, 0, 0), 1)

        cv2.imshow("day2 yolo", frame)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()
    print("bye～")


if __name__ == "__main__":
    main()