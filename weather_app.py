import sys
import requests
from bs4 import BeautifulSoup
from PySide6.QtWidgets import QApplication, QMainWindow, QLabel, QVBoxLayout, QWidget, QLineEdit, QPushButton, QMessageBox, QHBoxLayout, QGridLayout
from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap

class WeatherApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("全国天气预报")
        self.setGeometry(100, 100, 600, 400)

        self.label = QLabel("请输入城市名称并点击查询", self)
        self.label.setAlignment(Qt.AlignCenter)

        self.city_input = QLineEdit(self)
        self.city_input.setPlaceholderText("请输入城市名称")

        self.query_button = QPushButton("查询", self)
        self.query_button.clicked.connect(self.fetch_weather)

        self.weather_icon_label = QLabel(self)
        self.weather_icon_label.setAlignment(Qt.AlignCenter)

        self.weather_info_label = QLabel(self)
        self.weather_info_label.setAlignment(Qt.AlignCenter)

        layout = QVBoxLayout()
        input_layout = QHBoxLayout()
        input_layout.addWidget(self.city_input)
        input_layout.addWidget(self.query_button)

        layout.addWidget(self.label)
        layout.addLayout(input_layout)
        layout.addWidget(self.weather_icon_label)
        layout.addWidget(self.weather_info_label)

        container = QWidget()
        container.setLayout(layout)
        self.setCentralWidget(container)

    def fetch_weather(self):
        city = self.city_input.text().strip()
        if not city:
            QMessageBox.warning(self, "输入错误", "请输入城市名称")
            return

        # 获取城市ID
        city_id = self.get_city_id(city)
        if not city_id:
            QMessageBox.warning(self, "输入错误", "未找到该城市")
            return

        url = f"http://www.weather.com.cn/weather/{city_id}.shtml"
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3"
        }
        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            soup = BeautifulSoup(response.content, 'html.parser')
            try:
                # 提取天气信息
                temperature = soup.find('p', class_='tem').find('span').text
                condition = soup.find('p', class_='wea').text
                wind = soup.find('p', class_='win').text

                # 提取天气图标
                icon_url = soup.find('img', class_='wea_img')['src']
                icon_response = requests.get(f"http://www.weather.com.cn{icon_url}")
                pixmap = QPixmap()
                pixmap.loadFromData(icon_response.content)
                self.weather_icon_label.setPixmap(pixmap.scaled(100, 100, Qt.KeepAspectRatio))

                self.weather_info_label.setText(f"地点: {city}\n温度: {temperature}°C\n天气: {condition}\n风向: {wind}")
            except Exception as e:
                self.label.setText(f"解析天气数据失败: {str(e)}")
        else:
            self.label.setText("无法获取天气数据")

    def get_city_id(self, city):
        # 这里可以使用一个简单的城市ID映射表，或者从某个API获取城市ID
        # 为了简化示例，我们使用一个简单的映射表
        city_id_map = {
            "长沙": "101250101",
            "北京": "101010100",
            "上海": "101020100",
            "广州": "101280101",
            "深圳": "101280601",
            # 添加更多城市ID
        }
        return city_id_map.get(city)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = WeatherApp()
    window.show()
    sys.exit(app.exec())