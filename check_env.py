"""环境自检：确认寒假项目要用的库都装好了。
在 PyCharm 里直接右键运行本文件即可。
"""

import importlib

PACKAGES = [
    ("cv2", "OpenCV 图像处理"),
    ("numpy", "数值计算"),
    ("pandas", "数据分析"),
    ("matplotlib", "画图"),
    ("pygame", "2D 仿真小车"),
    ("torch", "深度学习引擎"),
    ("ultralytics", "YOLO 目标检测"),
]


def main():
    ok = True
    for module_name, desc in PACKAGES:
        try:
            mod = importlib.import_module(module_name)
            version = getattr(mod, "__version__", "?")
            print(f"[OK]   {module_name:<12} {version:<12} {desc}")
        except ImportError:
            ok = False
            print(f"[缺失] {module_name:<12} {'':<12} {desc}")

    print()
    if ok:
        print("全部就绪，可以开工啦！")
    else:
        print("有库没装好，把上面的输出发给阿呜看看。")


if __name__ == "__main__":
    main()