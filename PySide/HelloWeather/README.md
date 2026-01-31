# 中国天气网天气预报查询程序

这是一个使用PySide6作为界面，从weather.com.cn抓取天气预报的程序。

## 功能特点

- 支持多个城市的天气预报查询
- 显示一周的天气预报信息
- 包括日期、天气状况、温度和风向
- 后台线程抓取数据，不阻塞GUI
- 进度条显示抓取进度
- 美观的GUI界面

## 支持的城市

- 长沙
- 北京
- 上海
- 广州
- 深圳
- 成都
- 武汉
- 西安
- 杭州
- 南京

## 运行方式

### 方式一：直接运行GUI程序

```bash
python weather_gui.py
```

### 方式二：测试天气抓取模块

```bash
python weather_scraper.py
```

## 文件说明

- `weather_scraper.py` - 天气数据抓取模块
- `weather_gui.py` - PySide6 GUI界面程序
- `README.md` - 程序说明文档

## 依赖库

- PySide6 - GUI库
- requests - HTTP请求库
- beautifulsoup4 - HTML解析库

## 使用说明

1. 运行程序后，在下拉菜单中选择要查询的城市
2. 点击"查询天气"按钮
3. 等待进度条完成后，表格将显示一周的天气预报
4. 可以切换不同的城市进行查询

## 注意事项

- 程序依赖于中国天气网的网站结构，如果网站结构发生变化，可能需要更新抓取代码
- 请确保网络连接正常
- 程序使用了多线程，避免了GUI阻塞

## 技术细节

- 使用QThread进行后台数据抓取
- 使用requests发送HTTP请求
- 使用BeautifulSoup解析HTML
- 使用PySide6创建GUI界面
- 使用信号和槽机制进行线程间通信