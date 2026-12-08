"""1. 使用 pathlib.Path 创建路径对象 `data/user.json`；
2. 字典 `info = {"name":"张三", "city":"奥克兰"}`；
3. 把字典转 json 字符串（dumps），设置 ensure_ascii=False，打印字符串；
4. 把字典写入 json 文件（dump），再从文件加载回字典（load）；
5. 区分 4 个函数：load /dump/loads /dumps"""
from pathlib import Path
import json

file_path  = Path("data/user.json")
info = {"name": "张三", "city": "奥克兰"}

json_str = json.dumps(info, ensure_ascii= False, indent=2)
print(json_str)

with open(file_path, "w", encoding = "utf-8") as f:
    json.dumps(info, f, ensure_ascii= False, indent = 2)

with open(file_path, "r", encoding = "utf-8") as f:
    loaded_info = json.load(f)

print(loaded_info)