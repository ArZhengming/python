import sys
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QPushButton, QComboBox, QTableWidget, QTableWidgetItem,
    QProgressBar, QMessageBox, QHeaderView
)
from PySide6.QtCore import Qt, QThread, Signal
from PySide6.QtGui import QFont, QIcon
from weather_scraper import WeatherScraper


class WeatherFetcher(QThread):
    """
    天气数据抓取线程类，用于在后台线程中抓取天气数据
    避免阻塞GUI主线程
    """
    
    # 定义信号
    weather_fetched = Signal(list, list)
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
            # 抓取历史天气数据
            history_data = self.scraper.get_history_weather(self.city_name)
            self.progress_updated.emit(50)
            
            # 抓取未来天气数据
            forecast_data = self.scraper.get_forecast_weather(self.city_name)
            self.progress_updated.emit(75)
            
            if history_data and forecast_data:
                self.weather_fetched.emit(history_data, forecast_data)
            elif history_data:
                self.weather_fetched.emit(history_data, [])
            elif forecast_data:
                self.weather_fetched.emit([], forecast_data)
            else:
                self.error_occurred.emit("未获取到天气数据")
            
            self.progress_updated.emit(100)
            
        except Exception as e:
            self.error_occurred.emit(f"抓取天气数据时出错: {str(e)}")


class WeatherMainWindow(QMainWindow):
    """
    主窗口类，显示天气信息
    """
    
    def __init__(self):
        super().__init__()
        self.scraper = WeatherScraper()
        self.init_ui()
    
    def init_ui(self):
        """初始化用户界面"""
        self.setWindowTitle('中国天气网 - 天气预报')
        self.setGeometry(100, 100, 900, 800)
        
        # 创建中心部件
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # 创建主布局
        main_layout = QVBoxLayout(central_widget)
        
        # 标题
        title_label = QLabel('中国天气网 - 天气预报查询')
        title_label.setAlignment(Qt.AlignCenter)
        title_label.setFont(QFont('Arial', 18, QFont.Bold))
        title_label.setStyleSheet("color: #2c3e50; margin: 10px;")
        main_layout.addWidget(title_label)
        
        # 城市选择区域
        city_layout = QHBoxLayout()
        
        city_label = QLabel('选择城市:')
        city_label.setFont(QFont('Arial', 12))
        city_layout.addWidget(city_label)
        
        self.city_combo = QComboBox()
        self.city_combo.addItems(self.scraper.get_supported_cities())
        self.city_combo.setCurrentText('长沙')
        self.city_combo.setFont(QFont('Arial', 12))
        city_layout.addWidget(self.city_combo)
        
        self.fetch_button = QPushButton('查询天气')
        self.fetch_button.setFont(QFont('Arial', 12))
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
        self.fetch_button.clicked.connect(self.fetch_weather)
        city_layout.addWidget(self.fetch_button)
        
        city_layout.addStretch()
        main_layout.addLayout(city_layout)
        
        # 进度条
        self.progress_bar = QProgressBar()
        self.progress_bar.setVisible(False)
        main_layout.addWidget(self.progress_bar)
        
        # 历史天气表格
        history_label = QLabel('历史天气（前7天）')
        history_label.setFont(QFont('Arial', 14, QFont.Bold))
        history_label.setStyleSheet("color: #2c3e50; margin: 10px;")
        main_layout.addWidget(history_label)
        
        self.history_table = QTableWidget()
        self.history_table.setColumnCount(5)
        self.history_table.setHorizontalHeaderLabels(['日期', '图标', '天气状况', '温度', '风向'])
        self.history_table.setFont(QFont('Arial', 11))
        self.history_table.setStyleSheet("""
            QTableWidget {
                gridline-color: #bdc3c7;
                border: 1px solid #bdc3c7;
            }
            QHeaderView::section {
                background-color: #f8f9fa;
                font-weight: bold;
            }
        """)
        
        # 设置表头自适应
        header = self.history_table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(1, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(2, QHeaderView.Stretch)
        header.setSectionResizeMode(3, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(4, QHeaderView.Stretch)
        
        main_layout.addWidget(self.history_table)
        
        # 未来天气预报表格
        forecast_label = QLabel('未来天气预报（后7天）')
        forecast_label.setFont(QFont('Arial', 14, QFont.Bold))
        forecast_label.setStyleSheet("color: #2c3e50; margin: 10px;")
        main_layout.addWidget(forecast_label)
        
        self.forecast_table = QTableWidget()
        self.forecast_table.setColumnCount(5)
        self.forecast_table.setHorizontalHeaderLabels(['日期', '图标', '天气状况', '温度', '风向'])
        self.forecast_table.setFont(QFont('Arial', 11))
        self.forecast_table.setStyleSheet("""
            QTableWidget {
                gridline-color: #bdc3c7;
                border: 1px solid #bdc3c7;
            }
            QHeaderView::section {
                background-color: #f8f9fa;
                font-weight: bold;
            }
        """)
        
        # 设置表头自适应
        header = self.forecast_table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(1, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(2, QHeaderView.Stretch)
        header.setSectionResizeMode(3, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(4, QHeaderView.Stretch)
        
        main_layout.addWidget(self.forecast_table)
        
        # 状态栏
        self.statusBar().showMessage('就绪')
    
    def fetch_weather(self):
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
    
    def on_weather_fetched(self, history_data, forecast_data):
        """天气数据抓取完成处理"""
        # 更新历史天气表格
        self.history_table.setRowCount(len(history_data))
        
        for row, day in enumerate(history_data):
            # 日期
            self.history_table.setItem(row, 0, QTableWidgetItem(day['date']))
            
            # 天气图标
            icon = self.scraper.get_weather_icon(day['weather'])
            icon_item = QTableWidgetItem(icon)
            # 设置图标字体大小
            font = QFont('Arial', 20)
            icon_item.setFont(font)
            self.history_table.setItem(row, 1, icon_item)
            
            # 天气状况
            self.history_table.setItem(row, 2, QTableWidgetItem(day['weather']))
            
            # 温度
            self.history_table.setItem(row, 3, QTableWidgetItem(day['temperature']))
            
            # 风向
            self.history_table.setItem(row, 4, QTableWidgetItem(day['wind']))
        
        # 更新未来天气表格
        self.forecast_table.setRowCount(len(forecast_data))
        
        for row, day in enumerate(forecast_data):
            # 日期
            self.forecast_table.setItem(row, 0, QTableWidgetItem(day['date']))
            
            # 天气图标
            icon = self.scraper.get_weather_icon(day['weather'])
            icon_item = QTableWidgetItem(icon)
            # 设置图标字体大小
            font = QFont('Arial', 20)
            icon_item.setFont(font)
            self.forecast_table.setItem(row, 1, icon_item)
            
            # 天气状况
            self.forecast_table.setItem(row, 2, QTableWidgetItem(day['weather']))
            
            # 温度
            self.forecast_table.setItem(row, 3, QTableWidgetItem(day['temperature']))
            
            # 风向
            self.forecast_table.setItem(row, 4, QTableWidgetItem(day['wind']))
        
        # 启用按钮
        self.fetch_button.setEnabled(True)
        self.fetch_button.setText('查询天气')
        self.progress_bar.setVisible(False)
        
        self.statusBar().showMessage(f'已获取{len(history_data)}天历史天气和{len(forecast_data)}天未来天气')
    
    def on_error_occurred(self, error_message):
        """处理错误"""
        QMessageBox.critical(self, '错误', error_message)
        
        # 启用按钮
        self.fetch_button.setEnabled(True)
        self.fetch_button.setText('查询天气')
        self.progress_bar.setVisible(False)
        
        self.statusBar().showMessage('查询失败')
    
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