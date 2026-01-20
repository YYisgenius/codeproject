import sys
import os
import ctypes
from ctypes import wintypes
from PyQt6.QtCore import Qt, QUrl, QPoint
from PyQt6.QtWidgets import QApplication, QMainWindow, QVBoxLayout, QWidget, QSlider, QLabel, QPushButton, QHBoxLayout, QFrame
from PyQt6.QtWebEngineWidgets import QWebEngineView
from PyQt6.QtWebEngineCore import QWebEngineProfile, QWebEngineScript, QWebEnginePage, QWebEngineSettings

# Win32 API 常量定义 (用于控制窗口透明)
GWL_EXSTYLE = -20
WS_EX_LAYERED = 0x80000
LWA_COLORKEY = 0x1  # 色键透明 (指定颜色透明)
LWA_ALPHA = 0x2     # 全局透明 (整体半透明)

class DraggableWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.oldPos = self.pos()
        
        # 1. 设置窗口标志
        # FramelessWindowHint: 无边框
        # WindowStaysOnTopHint: 永远置顶
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint | Qt.WindowType.WindowStaysOnTopHint)
        
        # 2. 这里的背景处理逻辑：
        # 我们不使用Qt原生的 WA_TranslucentBackground，因为它在某些显卡上会导致问题。
        # 我们使用 Windows API 的 "色键 (Color Key)" 技术。
        
        # 3. 设置中心控件和布局
        self.central_widget = QWidget()
        self.central_widget.setStyleSheet("background: #FFFFFF;") # 默认设置为白色背景 (这是我们将要透明掉的颜色)
        self.setCentralWidget(self.central_widget)
        
        self.layout = QVBoxLayout(self.central_widget)
        self.layout.setContentsMargins(0, 0, 0, 0)
        self.layout.setSpacing(0)

        # 4. 自定义标题栏 (控制条)
        # 这是一个灰色的条，用于拖拽窗口
        self.control_bar = QFrame()
        self.control_bar.setStyleSheet("background-color: #f0f0f0; border-bottom: 1px solid #ccc;")
        self.control_bar.setFixedHeight(30)
        self.control_bar_layout = QHBoxLayout(self.control_bar)
        self.control_bar_layout.setContentsMargins(5, 0, 5, 0)

        # 标题文字
        self.title_label = QLabel("Moyu Reader (Chroma Key Mode)")
        self.title_label.setStyleSheet("color: black; font-weight: bold;")
        self.control_bar_layout.addWidget(self.title_label)
        self.control_bar_layout.addStretch()

        # 5. 透明度滑块 (控制全局不透明度)
        self.opacity_slider = QSlider(Qt.Orientation.Horizontal)
        self.opacity_slider.setRange(20, 100) # 范围 20% - 100%
        self.opacity_slider.setValue(100)
        self.opacity_slider.setFixedWidth(100)
        self.opacity_slider.setToolTip("调节整体透明度")
        self.opacity_slider.valueChanged.connect(self.update_window_attributes) # 滑动时更新窗口属性
        self.control_bar_layout.addWidget(self.opacity_slider)
        
        # 6. "透" 按钮 (控制背景是否消失)
        self.transparency_toggle = QPushButton("透")
        self.transparency_toggle.setCheckable(True)
        self.transparency_toggle.setChecked(True) # 默认开启
        self.transparency_toggle.setFixedWidth(30)
        self.transparency_toggle.setToolTip("开关背景透明 (色键)")
        self.transparency_toggle.setStyleSheet("""
            QPushButton { background: #ddd; border: 1px solid #999; }
            QPushButton:checked { background: #4CAF50; color: white; border: 1px solid #4CAF50; }
        """)
        self.transparency_toggle.toggled.connect(self.update_window_attributes) # 点击时更新
        self.control_bar_layout.addWidget(self.transparency_toggle)
        
        # 7. 关闭按钮
        self.close_btn = QPushButton("X")
        self.close_btn.setFixedWidth(20)
        self.close_btn.setStyleSheet("color: red; font-weight: bold; background: transparent;")
        self.close_btn.clicked.connect(self.close)
        self.control_bar_layout.addWidget(self.close_btn)

        self.layout.addWidget(self.control_bar)

        # 8. Web浏览器组件 (核心阅读区域)
        self.browser = QWebEngineView()
        
        # 浏览器设置：开启JS，允许跨域
        settings = self.browser.settings()
        settings.setAttribute(QWebEngineSettings.WebAttribute.JavascriptEnabled, True)
        settings.setAttribute(QWebEngineSettings.WebAttribute.LocalContentCanAccessRemoteUrls, True)
        
        # 注入CSS样式 (强制网页背景为白色，以便被色键过滤)
        self.inject_styles()
        
        # 设置 User-Agent (伪装成标准Chrome浏览器，防止被识别为爬虫)
        profile = self.browser.page().profile()
        profile.setHttpUserAgent("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")
        
        # 加载完成后再次确认注入
        self.browser.loadFinished.connect(self.on_page_loaded)

        # 9. 加载微信读书网址
        self.browser.setUrl(QUrl("https://weread.qq.com/"))
        
        self.layout.addWidget(self.browser)

        self.resize(800, 600)
        
        # 显示窗口
        self.show()
        # 初始化透明属性
        self.update_window_attributes()


    def on_page_loaded(self, success=True):
        """页面加载完成后的回调"""
        print("[Python] 页面加载完成")
        self.inject_styles() # 再次注入样式以防万一

    def inject_styles(self):
        """
        注入自定义CSS
        目标：
        1. 强制所有背景变为纯白色 (#FFFFFF) -> 这样系统才能把白色变透明
        2. 强制文字变为纯黑色 (#000000) -> 保证文字清晰可见
        """
        css = """
        body, html, #app, .app_content, .reader_container, .wr_white {
            background-color: #FFFFFF !important;
            background: #FFFFFF !important;
        }
        * {
            color: #000000 !important;
            text-rendering: optimizeLegibility !important;
        }
        """
        script = QWebEngineScript()
        script.setName("MoyuStyles")
        script.setSourceCode(css)
        script.setInjectionPoint(QWebEngineScript.InjectionPoint.DocumentReady)
        script.setWorldId(QWebEngineScript.ScriptWorldId.MainWorld)
        self.browser.page().scripts().insert(script)

    def mousePressEvent(self, event):
        """鼠标按下事件：记录按下的位置，用于拖动"""
        if event.button() == Qt.MouseButton.LeftButton and self.control_bar.underMouse():
            self.oldPos = event.globalPosition().toPoint()

    def mouseMoveEvent(self, event):
        """鼠标移动事件：计算偏移量并移动窗口"""
        if event.buttons() == Qt.MouseButton.LeftButton and self.control_bar.underMouse():
            delta = event.globalPosition().toPoint() - self.oldPos
            self.move(self.pos() + delta)
            self.oldPos = event.globalPosition().toPoint()

    def update_window_attributes(self, _=None):
        """
        [核心功能] 更新窗口的透明属性
        使用 Windows SetLayeredWindowAttributes API
        """
        # 获取状态
        alpha_val = self.opacity_slider.value() # 滑块值 (20-100)
        is_transparent = self.transparency_toggle.isChecked() # "透" 按钮状态
        
        opacity = int(alpha_val * 2.55) # 转换为 0-255 的整数
        hwnd = self.winId().__int__()   # 获取窗口句柄
        user32 = ctypes.windll.user32
        
        # 设置标志位
        dwFlags = LWA_ALPHA # 始终启用全局透明度
        if is_transparent:
            dwFlags = dwFlags | LWA_COLORKEY # 如果开启"透"，则启用色键
            
        # 色键颜色：白色 (0x00FFFFFF)
        # 这意味着：窗口上所有纯白色的像素都会变成完全透明
        color_key = 0x00FFFFFF
        
        # 设置窗口扩展样式为分层窗口 (Layered Window)
        style = user32.GetWindowLongW(hwnd, GWL_EXSTYLE)
        if not (style & WS_EX_LAYERED):
             user32.SetWindowLongW(hwnd, GWL_EXSTYLE, style | WS_EX_LAYERED)
             
        # 应用透明属性
        user32.SetLayeredWindowAttributes(hwnd, color_key, opacity, dwFlags)

if __name__ == "__main__":
    # [重要] 强制使用软件渲染
    # 这一步非常关键！
    # 因为启用显卡加速后，网页内容会由 GPU 直接绘制，Windows 的色键透明 (GDI API) 无法穿透 GPU 层。
    # 强制软件渲染 (--angle=software) 让网页绘制在 GDI 表面上，从而实现透明。
    # --force-color-profile=srgb 防止颜色偏差导致白色不纯。
    os.environ["QTWEBENGINE_CHROMIUM_FLAGS"] = "--angle=software --force-color-profile=srgb"
        
    app = QApplication(sys.argv)
    window = DraggableWindow()
    sys.exit(app.exec())
