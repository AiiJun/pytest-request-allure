import pytest
from baseTools.my_logger import my_logger
import os
import shutil

obj_path = os.path.dirname(__file__)
# 定义报告路径
JSON_REPORT_DIR = "./report/json"
HTML_REPORT_DIR = "./report/html"

if __name__ == '__main__':
    # 运行前清空旧json报告（解决你需求：每次运行删除旧json）
    if os.path.exists(JSON_REPORT_DIR):
        shutil.rmtree(JSON_REPORT_DIR)
        print(f"已删除旧报告目录：{JSON_REPORT_DIR}")

    my_logger.info("开始执行接口自动化测试用例".center(50,"*"))
    pytest.main()
    my_logger.info("接口自动化测试用例执行完成".center(50,"*"))

    # 生成html报告，--clean 清空旧html
    os.system(f"allure generate {JSON_REPORT_DIR} -o {HTML_REPORT_DIR} --clean")
    my_logger.info("测试报告生成成功".center(50,"*"))

    # 打开报告
    os.system(f"allure open {HTML_REPORT_DIR}")