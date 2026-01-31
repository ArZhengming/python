import requests
from bs4 import BeautifulSoup
import urllib.request

def get_weather_forecast():
    """
    获取湖南道县的天气预报
    """
    # 道县天气预报的URL
    url = 'https://www.weather.com.cn/weather/101251005.shtml'
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3'}
    try:
        # 发送HTTP请求
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        response.encoding = response.apparent_encoding
        # 解析HTML内容
        soup = BeautifulSoup(response.text, 'html.parser')
        # 提取当天的天气信息
        today_weather = soup.select_one('.t .sky')
        if today_weather is None:
            print("未找到当天天气信息区域。")
            return {}

        # 提取天气描述
        wea_tag = today_weather.select_one('p.wea')
        weather_desc = wea_tag.text.strip() if wea_tag else "未获取到天气描述"

        # 提取温度范围
        tem_tag = today_weather.select_one('p.tem')
        temperature = tem_tag.text.strip() if tem_tag else "未获取到温度范围"

        # 提取风力信息
        win_tag = today_weather.select_one('p.win')
        wind = win_tag.text.strip() if win_tag else "未获取到风力信息"

        # 提取天气图标链接
        img_tag = today_weather.select_one('img')
        icon_filename = None
        if img_tag and 'src' in img_tag.attrs:
            icon_url = 'https:' + img_tag['src']
            try:
                # 下载天气图标
                icon_filename = 'daoxian_weather_icon.png'
                urllib.request.urlretrieve(icon_url, icon_filename)
            except Exception as e:
                print(f"下载天气图标时出错: {e}")
        else:
            print("未找到天气图标。")

        weather_info = {
            '天气描述': weather_desc,
            '温度范围': temperature,
            '风力信息': wind,
            '天气图标文件': icon_filename
        }

        return weather_info
    except requests.RequestException as e:
        print(f"请求出错: {e}")
        return {}
    except Exception as e:
        print(f"发生错误: {e}")
        return {}

if __name__ == "__main__":
    forecast = get_weather_forecast()
    if forecast:
        print("湖南道县当天天气预报:")
        for key, value in forecast.items():
            print(f"{key}: {value}")
    else:
        print("未能获取到天气预报信息。")