# Moyu Reader - 摸鱼阅读器

一个可以在Windows上实现隐蔽阅读的工具,可以浮在Word等工作软件上方进行阅读。

## 功能
- 无边框窗口,始终置顶
- 可调节背景透明度(文字保持可见)
- 可拖动窗口位置
- 加载微信读书网页版

## 运行
```powershell
cd c:/Users/yyisg/Desktop/codeproject/moyu-reader
python main.py
```

程序会自动打开微信读书网页版。

## 使用步骤
1. 运行程序后,用微信扫描二维码登录
2. 选择并打开一本书
3. 调整透明度滑块:
   - 左侧(0) = 完全透明背景
   - 右侧(100) = 不透明白色背景
4. 将窗口拖动到Word文档上方,实现"隐蔽阅读"

## 切换到测试模式
如果需要测试透明度功能,可以修改 `main.py` 第73-74行:
```python
# 注释掉微信读书这行
# self.browser.setUrl(QUrl("https://weread.qq.com/"))
# 取消注释test.html这行
self.browser.setUrl(QUrl.fromLocalFile(os.path.abspath("test.html")))
```

## 控制说明
- **拖动窗口**: 点击顶部控制栏拖动
- **透明度滑块**: 
  - 左侧(0) = 完全透明背景
  - 右侧(100) = 不透明白色背景
- **关闭按钮**: 点击红色X关闭程序
