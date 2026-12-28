"""Day 1：打开摄像头，看到实时画面。
用法：在 PyCharm 里右键 Run 本文件。
退出：点一下画面窗口，按英文 q 键。

这是项目流水线的第一环：OpenCV 负责"取画面"，
以后 YOLO 就吃这里读到的每一帧 frame。
"""

import cv2


def main():
    # 0 表示电脑自带的第一个摄像头（有外接摄像头可试 1）
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("摄像头打不开：检查是否被其他软件占用，或试试把 0 改成 1")
        return

    print("摄像头已打开，按 q 退出（先点一下画面窗口再按）")

    while True:
        ok, frame = cap.read()  # frame 就是一张画面（numpy 数组）
        if not ok:
            print("读取画面失败，退出")
            break

        # 在画面左上角写一行字，顺便看看画面尺寸
        h, w = frame.shape[:2]
        cv2.putText(frame, f"{w}x{h}  press q to quit", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)

        cv2.imshow("day1 camera", frame)

        # 每 1 毫秒检查一次键盘；按 q 就退出循环
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    # 收尾：释放摄像头、关掉窗口（养成好习惯）
    cap.release()
    cv2.destroyAllWindows()
    print("bye～摄像头已释放")


if __name__ == "__main__":
    main()