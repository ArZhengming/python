import requests
from bs4 import BeautifulSoup
import re


class WeatherScraper:
    """
    天气数据抓取类，用于从weather.com.cn抓取指定城市的天气预报
    """
    
    def __init__(self):
        self.base_url = "http://www.weather.com.cn/weather/{}.shtml"
        self.history_url = "http://www.weather.com.cn/weather15d/{}.shtml"
        self.city_codes = {
            "长沙": "101250101",
            "北京": "101010100",
            "上海": "101020100",
            "广州": "101280101",
            "深圳": "101280601",
            "成都": "101270101",
            "武汉": "101200101",
            "西安": "101110101",
            "杭州": "101210101",
            "南京": "101190101"
        }
        # 天气图标映射字典
        self.weather_icons = {
            # 晴天
            "晴": "☀️",
            "晴转多云": "🌤️",
            "多云": "☁️",
            "阴": "☁️",
            # 雨天
            "小雨": "🌧️",
            "中雨": "🌧️",
            "大雨": "🌧️",
            "暴雨": "🌧️",
            "雷阵雨": "⛈️",
            "阵雨": "🌦️",
            "小雨转中雨": "🌧️",
            "中雨转大雨": "🌧️",
            "大雨转暴雨": "🌧️",
            # 雪天
            "小雪": "❄️",
            "中雪": "❄️",
            "大雪": "❄️",
            "暴雪": "❄️",
            "雨夹雪": "🌨️",
            "小雨转雨夹雪": "🌨️",
            "中雨转雨夹雪": "🌨️",
            "雨夹雪转多云": "🌨️",
            # 其他
            "雾": "🌫️",
            "霾": "😶‍🌫️",
            "浮尘": "💨",
            "扬沙": "💨",
            "沙尘暴": "💨"
        }
    
    def get_weather(self, city_name="长沙"):
        """
        获取指定城市的一周天气预报
        
        参数:
            city_name: 城市名称，默认为"长沙"
            
        返回:
            包含天气信息的列表，每个元素是一个字典，包含日期、天气、温度、风向等信息
        """
        return self.get_forecast_weather(city_name)
    
    def get_forecast_weather(self, city_name="长沙"):
        """
        获取指定城市的未来7天天气预报
        
        参数:
            city_name: 城市名称，默认为"长沙"
            
        返回:
            包含天气信息的列表，每个元素是一个字典，包含日期、天气、温度、风向等信息
        """
        if city_name not in self.city_codes:
            raise ValueError(f"不支持的城市: {city_name}")
        
        city_code = self.city_codes[city_name]
        url = self.base_url.format(city_code)
        
        try:
            # 发送HTTP请求
            headers = {
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
            }
            response = requests.get(url, headers=headers)
            response.encoding = "utf-8"
            
            if response.status_code != 200:
                raise Exception(f"请求失败，状态码: {response.status_code}")
            
            # 解析HTML
            soup = BeautifulSoup(response.text, "html.parser")
            
            # 找到天气数据区域
            weather_list = []
            
            # 首先尝试查找id为7d的div（中国天气网的标准结构）
            seven_day_div = soup.find("div", id="7d")
            if seven_day_div:
                days = seven_day_div.find_all("li")
                if days:
                    print(f"找到{len(days)}天的天气数据")
                    for day in days[:7]:  # 只取前7天
                        weather_info = {}
                        
                        # 日期
                        date = day.find("h1").text if day.find("h1") else ""
                        weather_info["date"] = date
                        
                        # 天气状况
                        weather = day.find("p", class_="wea").text if day.find("p", class_="wea") else ""
                        weather_info["weather"] = weather
                        
                        # 温度
                        temp = day.find("p", class_="tem").text if day.find("p", class_="tem") else ""
                        temp = temp.replace("\n", "").strip()
                        weather_info["temperature"] = temp
                        
                        # 风向
                        wind = day.find("p", class_="win").text if day.find("p", class_="win") else ""
                        wind = wind.replace("\n", "").strip()
                        weather_info["wind"] = wind
                        
                        weather_list.append(weather_info)
            
            # 如果上述方法失败，尝试其他选择器
            if not weather_list:
                # 查找7天天气预报 - 可能的结构变化
                forecast_divs = soup.find_all("div", class_="t clearfix")
                
                if not forecast_divs:
                    # 尝试其他选择器
                    forecast_divs = soup.find_all("div", class_="forecast clearfix")
                
                if not forecast_divs:
                    # 尝试直接查找li标签
                    days = soup.find_all("li", class_="sky skyid lv3 on")
                else:
                    days = forecast_divs[0].find_all("li") if forecast_divs else []
                
                if days:
                    print(f"找到{len(days)}天的天气数据")
                    for day in days[:7]:  # 只取前7天
                        weather_info = {}
                        
                        # 日期
                        date = day.find("h1").text if day.find("h1") else ""
                        weather_info["date"] = date
                        
                        # 天气状况
                        weather = day.find("p", class_="wea").text if day.find("p", class_="wea") else ""
                        weather_info["weather"] = weather
                        
                        # 温度
                        temp = day.find("p", class_="tem").text if day.find("p", class_="tem") else ""
                        temp = temp.replace("\n", "").strip()
                        weather_info["temperature"] = temp
                        
                        # 风向
                        wind = day.find("p", class_="win").text if day.find("p", class_="win") else ""
                        wind = wind.replace("\n", "").strip()
                        weather_info["wind"] = wind
                        
                        weather_list.append(weather_info)
            
            # 如果还是没有找到，尝试查找所有的li标签
            if not weather_list:
                # 查找所有包含h1和p标签的li
                all_li = soup.find_all("li")
                potential_days = []
                
                for li in all_li:
                    if li.find("h1") and li.find("p", class_="wea"):
                        potential_days.append(li)
                
                if potential_days:
                    print(f"找到{len(potential_days)}天的天气数据")
                    for day in potential_days[:7]:
                        weather_info = {}
                        
                        # 日期
                        date = day.find("h1").text if day.find("h1") else ""
                        weather_info["date"] = date
                        
                        # 天气状况
                        weather = day.find("p", class_="wea").text if day.find("p", class_="wea") else ""
                        weather_info["weather"] = weather
                        
                        # 温度
                        temp = day.find("p", class_="tem").text if day.find("p", class_="tem") else ""
                        temp = temp.replace("\n", "").strip()
                        weather_info["temperature"] = temp
                        
                        # 风向
                        wind = day.find("p", class_="win").text if day.find("p", class_="win") else ""
                        wind = wind.replace("\n", "").strip()
                        weather_info["wind"] = wind
                        
                        weather_list.append(weather_info)
            
            print(f"最终获取到{len(weather_list)}天的天气数据")
            return weather_list
            
        except Exception as e:
            print(f"抓取天气数据时出错: {e}")
            return []
    
    def get_history_weather(self, city_name="长沙"):
        """
        获取指定城市的历史天气数据
        
        参数:
            city_name: 城市名称，默认为"长沙"
            
        返回:
            包含历史天气信息的列表，每个元素是一个字典，包含日期、天气、温度、风向等信息
        """
        if city_name not in self.city_codes:
            raise ValueError(f"不支持的城市: {city_name}")
        
        city_code = self.city_codes[city_name]
        url = self.history_url.format(city_code)
        
        try:
            # 发送HTTP请求
            headers = {
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
            }
            response = requests.get(url, headers=headers)
            response.encoding = "utf-8"
            
            if response.status_code != 200:
                raise Exception(f"请求失败，状态码: {response.status_code}")
            
            # 解析HTML
            soup = BeautifulSoup(response.text, "html.parser")
            
            # 找到天气数据区域
            weather_list = []
            
            # 尝试查找id为15d的div
            fifteen_day_div = soup.find("div", id="15d")
            if fifteen_day_div:
                days = fifteen_day_div.find_all("li")
                if days:
                    print(f"找到{len(days)}天的历史天气数据")
                    # 取后7天作为历史天气
                    for day in days[-7:]:  # 取后7天
                        weather_info = {}
                        
                        # 日期
                        date = day.find("h1").text if day.find("h1") else ""
                        weather_info["date"] = date
                        
                        # 天气状况
                        weather = day.find("p", class_="wea").text if day.find("p", class_="wea") else ""
                        weather_info["weather"] = weather
                        
                        # 温度
                        temp = day.find("p", class_="tem").text if day.find("p", class_="tem") else ""
                        temp = temp.replace("\n", "").strip()
                        weather_info["temperature"] = temp
                        
                        # 风向
                        wind = day.find("p", class_="win").text if day.find("p", class_="win") else ""
                        wind = wind.replace("\n", "").strip()
                        weather_info["wind"] = wind
                        
                        weather_list.append(weather_info)
            
            print(f"最终获取到{len(weather_list)}天的历史天气数据")
            return weather_list
            
        except Exception as e:
            print(f"抓取历史天气数据时出错: {e}")
            return []
    
    def get_supported_cities(self):
        """
        获取支持的城市列表
        
        返回:
            支持的城市名称列表
        """
        return list(self.city_codes.keys())
    
    def get_weather_icon(self, weather_text):
        """
        根据天气文本获取对应的天气图标
        
        参数:
            weather_text: 天气文本，如"晴"、"小雨"等
            
        返回:
            对应的天气图标emoji
        """
        # 精确匹配
        if weather_text in self.weather_icons:
            return self.weather_icons[weather_text]
        
        # 模糊匹配
        for key in self.weather_icons:
            if key in weather_text or weather_text in key:
                return self.weather_icons[key]
        
        # 默认图标
        return "🌤️"


if __name__ == "__main__":
    # 测试天气抓取功能
    scraper = WeatherScraper()
    print("支持的城市:", scraper.get_supported_cities())
    
    # 抓取长沙的天气预报
    print("\n长沙一周天气预报:")
    weather_data = scraper.get_weather("长沙")
    if weather_data:
        for day in weather_data:
            print(f"{day['date']}: {day['weather']}，{day['temperature']}，{day['wind']}")
    else:
        print("未获取到天气数据，请检查网络连接或网站结构是否变化")