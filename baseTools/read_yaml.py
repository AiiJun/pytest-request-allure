import yaml
from baseTools.my_logger import my_logger

def my_read_yaml(file_name, key_word=None):
    my_logger.info("读取测试数据, 数据文件为：{}".format(file_name))
    with open(file=file_name, encoding="utf-8") as f:
        values = yaml.safe_load(f)
    if key_word:
        new_values = []
        for value in values:
            if value["key_word"] == key_word:
                new_values.append(value)
        return new_values
    else: 
        return values

