import os
import sys
import webview

def get_resource_path(relative_path):
    if hasattr(sys, '_MEIPASS'):
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(os.path.abspath('.'), relative_path)

if __name__ == '__main__':
    target = "https://example.com" if False else get_resource_path('index.html')
    webview.create_window(
        "Ghi Chú Nhanh",
        target,
        width=1024,
        height=720,
        resizable=True,
        fullscreen=False
    )
    webview.start()
