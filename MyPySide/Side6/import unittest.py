import unittest
from MyPySide.Side6.5-窗口类(QWidget)的常用 api 讲解① import Window

class TestWindowInit(unittest.TestCase):

    def test_init(self):
        # 创建窗口实例
        window = Window()

        # 断言窗口是否创建成功
        self.assertIsNotNone(window)

if __name__ == '__main__':
    unittest.main()
