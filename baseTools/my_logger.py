import logging
import time
import os

class MyLogger():

    def __init__(self):
        # 定义一个记录器
        self.logger = logging.getLogger()
        # 设置记录器的日志级别
        self.logger.setLevel(logging.DEBUG)

        # 定义一个控制台输出的处理器
        sh = logging.StreamHandler()
        # 设置处理器的日志级别
        sh.setLevel(logging.INFO)

        file_name = "{}.log".format(time.strftime("%Y-%m-%d"))
        # 获取当前文件目录
        cmd_path = os.path.dirname(__file__)
        cmd_path = os.path.join(cmd_path, "..", "log")
        if not os.path.isdir(cmd_path):
            os.makedirs(cmd_path)
        # print(cmd_path)
        # 定义一个文本输出的处理器
        fh = logging.FileHandler(os.path.join(cmd_path, file_name),encoding='utf-8')
        # 设置文本日志等级
        fh.setLevel(logging.INFO)

        # 定义日志输出格式
        formatter = logging.Formatter("%(asctime)s|%(levelname)s|%(filename)s|%(lineno)s|%(message)s")
        # 设置处理器的日志输出格式
        sh.setFormatter(formatter)
        fh.setFormatter(formatter)

        # 将处理器添加到记录器重
        self.logger.addHandler(sh)
        self.logger.addHandler(fh)


my_logger = MyLogger().logger