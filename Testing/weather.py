import requests
from bs4 import BeautifulSoup

def get_weather(city):
    url = f"http://www.weather.com.cn/weather/{city}.shtml"
    response = requests.get(url)
    response.encoding = 'utf-8'
    soup = BeautifulSoup(response.text, 'html.parser')
    
    # 获取天气信息
    weather_data = []
    for item in soup.find_all('li', class_='sky'):
        date = item.find('h1').text
        weather = item.find('p', class_='wea').text
        temp = item.find('p', class_='tem').text.strip()
        weather_data.append(f"{date}: {weather}, {temp}")
    
    return weather_data


import sys
from PySide6.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QPushButton

class WeatherApp(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()
    
    def initUI(self):
        self.setWindowTitle('天气预报')
        self.setGeometry(100, 100, 400, 300)
        
        layout = QVBoxLayout()
        
        self.label = QLabel('点击按钮获取天气预报', self)
        layout.addWidget(self.label)
        
        self.button = QPushButton('获取天气', self)
        self.button.clicked.connect(self.show_weather)
        layout.addWidget(self.button)
        
        self.setLayout(layout)
    
    def show_weather(self):
        city = '101010100'  # 北京的城市代码
        weather_data = get_weather(city)
        self.label.setText('\n'.join(weather_data))

if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = WeatherApp()
    ex.show()
    sys.exit(app.exec())
