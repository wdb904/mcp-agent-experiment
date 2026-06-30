from mcp.server.fastmcp import FastMCP
import requests
import os

mcp = FastMCP("实验助手")

# 工具1：读取本地文本文件
@mcp.tool()
def read_local_file(file_path: str) -> str:
    """读取本地文本文件"""
    try:
        if not os.path.exists(file_path):
            return "文件不存在"
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()
    except Exception as e:
        return str(e)

# 工具2：查询城市天气
@mcp.tool()
def get_city_weather(city_name: str) -> str:
    """查询实时天气"""
    resp = requests.get(f"https://wttr.in/{city_name}?format=j1")
    data = resp.json()
    temp = data["current_condition"][0]["temp_C"]
    weather = data["current_condition"][0]["weatherDesc"][0]["value"]
    return f"{city_name}：{weather}，温度{temp}℃"

if __name__ == "__main__":
    mcp.run()
