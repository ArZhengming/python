import sys
import os

# 添加HelloWeather目录到Python路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'HelloWeather'))

from PySide6.QtWidgets import (
    QApplication, QMainWindow, QTableWidgetItem, QMessageBox
)
from PySide6.QtCore import QThread, Signal, Qt
from weather_scraper import WeatherScraper

# 导入.ui文件转换后的Python代码
from ui_weather_ui import Ui_MainWindow


class WeatherFetcher(QThread):
    """
    天气数据抓取线程类，用于在后台线程中抓取天气数据
    避免阻塞GUI主线程
    """
    
    # 定义信号
    weather_fetched = Signal(list)
    error_occurred = Signal(str)
    progress_updated = Signal(int)
    
    def __init__(self, city_name):
        super().__init__()
        self.city_name = city_name
        self.scraper = WeatherScraper()
    
    def run(self):
        """线程执行函数"""
        try:
            self.progress_updated.emit(25)
            # 抓取天气数据
            weather_data = self.scraper.get_weather(self.city_name)
            self.progress_updated.emit(75)
            
            if weather_data:
                self.weather_fetched.emit(weather_data)
            else:
                self.error_occurred.emit("未获取到天气数据")
            
            self.progress_updated.emit(100)
            
        except Exception as e:
            self.error_occurred.emit(f"抓取天气数据时出错: {str(e)}")


class WeatherMainWindow(QMainWindow, Ui_MainWindow):
    """
    主窗口类，使用Qt Designer设计的界面
    """
    
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.scraper = WeatherScraper()
        self.init_ui()
    
    def init_ui(self):
        """初始化用户界面"""
        # 填充城市列表
        self.city_combo.addItems(self.scraper.get_supported_cities())
        self.city_combo.setCurrentText('长沙')
        
        # 设置表格
        from PySide6.QtWidgets import QHeaderView
        self.weather_table.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeToContents)
        self.weather_table.horizontalHeader().setSectionResizeMode(1, QHeaderView.Stretch)
        self.weather_table.horizontalHeader().setSectionResizeMode(2, QHeaderView.ResizeToContents)
        self.weather_table.horizontalHeader().setSectionResizeMode(3, QHeaderView.Stretch)
        
        # 设置样式
        self.fetch_button.setStyleSheet("""
            QPushButton {
                background-color: #3498db;
                color: white;
                border: none;
                padding: 8px 16px;
                border-radius: 4px;
            }
            QPushButton:hover {
                background-color: #2980b9;
            }
        """)
        
        self.title_label.setStyleSheet("color: #2c3e50; margin: 10px;")
        
        self.statusbar.showMessage('就绪')
    
    def on_fetch_button_clicked(self):
        """开始抓取天气数据"""
        city_name = self.city_combo.currentText()
        
        # 禁用按钮
        self.fetch_button.setEnabled(False)
        self.fetch_button.setText('查询中...')
        self.progress_bar.setVisible(True)
        self.progress_bar.setValue(0)
        
        # 创建并启动天气抓取线程
        self.fetcher = WeatherFetcher(city_name)
        self.fetcher.weather_fetched.connect(self.on_weather_fetched)
        self.fetcher.error_occurred.connect(self.on_error_occurred)
        self.fetcher.progress_updated.connect(self.on_progress_updated)
        self.fetcher.start()
    
    def on_weather_fetched(self, weather_data):
        """天气数据抓取完成处理"""
        # 更新表格
        self.weather_table.setRowCount(len(weather_data))
        
        for row, day in enumerate(weather_data):
            # 日期
            self.weather_table.setItem(row, 0, QTableWidgetItem(day['date']))
            
            # 天气图标
            icon = self.scraper.get_weather_icon(day['weather'])
            icon_item = QTableWidgetItem(icon)
            # 设置图标字体大小
            font = QFont('Arial', 20)
            icon_item.setFont(font)
            self.weather_table.setItem(row, 1, icon_item)
            
            # 天气状况
            self.weather_table.setItem(row, 2, QTableWidgetItem(day['weather']))
            
            # 温度
            self.weather_table.setItem(row, 3, QTableWidgetItem(day['temperature']))
            
            # 风向
            self.weather_table.setItem(row, 4, QTableWidgetItem(day['wind']))
        
        # 启用按钮
        self.fetch_button.setEnabled(True)
        self.fetch_button.setText('查询天气')
        self.progress_bar.setVisible(False)
        
        self.statusbar.showMessage(f'已获取{len(weather_data)}天的天气数据')
    
    def on_error_occurred(self, error_message):
        """处理错误"""
        QMessageBox.critical(self, '错误', error_message)
        
        # 启用按钮
        self.fetch_button.setEnabled(True)
        self.fetch_button.setText('查询天气')
        self.progress_bar.setVisible(False)
        
        self.statusbar.showMessage('查询失败')
    
    def on_progress_updated(self, progress):
        """更新进度条"""
        self.progress_bar.setValue(progress)


def main():
    """
    主函数，启动应用程序
    """
    app = QApplication(sys.argv)
    window = WeatherMainWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == '__main__':
    main()