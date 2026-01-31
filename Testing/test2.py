import requests
from bs4 import BeautifulSoup

def get_weather():
    # 目标URL（以中国天气网为例）
    url = "http://www.weather.com.cn/weather/101250408.shtml"
    
    # 发送HTTP请求
    response = requests.get(url)
    response.encoding = 'utf-8'  # 设置编码
    
    # 解析HTML内容
    soup = BeautifulSoup(response.text, 'html.parser')
    
    # 查找天气信息
    weather_info = soup.find('ul', class_='t clearfix')
    
    if weather_info:
        # 提取天气信息
        for li in weather_info.find_all('li'):
            date = li.find('h1').text
            weather = li.find('p', class_='wea').text
            temperature = li.find('p', class_='tem').text.strip()
            print(f"日期: {date}, 天气: {weather}, 温度: {temperature}")
    else:
        print("未找到天气信息")

if __name__ == "__main__":
    get_weather()
