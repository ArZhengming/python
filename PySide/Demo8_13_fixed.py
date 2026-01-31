#!/usr/bin/env python3
"""
Qt Charts图例设置示例
修复了MarkerShapeFromSeries属性路径错误
"""
import sys
from PySide6 import QtCharts
from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout
from PySide6.QtCharts import (QChart, QChartView, QBarSeries, QBarSet, 
                              QValueAxis, QBarCategoryAxis, QLegend, QLegendMarker)
from PySide6.QtGui import QPainter, QColor, QFont
from PySide6.QtCore import Qt

class MyWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.init_ui()
    
    def init_ui(self):
        """初始化用户界面"""
        self.setWindowTitle("Qt Charts 图例设置")
        self.setGeometry(100, 100, 800, 600)
        
        # 创建数据集
        set0 = QBarSet("销售团队A")
        set1 = QBarSet("销售团队B")
        set2 = QBarSet("销售团队C")
        
        set0 << 100 << 200 << 150 << 180 << 220
        set1 << 150 << 180 << 120 << 200 << 170
        set2 << 80 << 120 << 100 << 150 << 190
        
        # 创建系列
        series = QBarSeries()
        series.append(set0)
        series.append(set1)
        series.append(set2)
        
        # 创建图表
        chart = QChart()
        chart.addSeries(series)
        chart.setTitle("各销售团队季度销售额对比")
        chart.setAnimationOptions(QChart.SeriesAnimations)
        
        # 设置坐标轴
        categories = ["Q1", "Q2", "Q3", "Q4", "Q5"]
        axis_x = QBarCategoryAxis()
        axis_x.append(categories)
        chart.addAxis(axis_x, Qt.AlignBottom)
        series.attachAxis(axis_x)
        
        axis_y = QValueAxis()
        axis_y.setRange(0, 300)
        chart.addAxis(axis_y, Qt.AlignLeft)
        series.attachAxis(axis_y)
        
        # 获取图例并设置属性
        legend = chart.legend()
        legend.setColor(Qt.yellow)
        pen = legend.pen()
        pen.setWidth(4)
        legend.setPen(pen)
        legend.setToolTip("销售团队的销售额对比")
        legend.setShowToolTips(True)
        
        # 修复：正确的MarkerShapeFromSeries属性路径
        legend.setMarkerShape(QtCharts.QLegend.MarkerShape.MarkerShapeFromSeries)
        
        for i in legend.markers():
            font = i.font()
            font.setPointSize(12)
            i.setFont(font)
            if i.type() == QtCharts.QLegendMarker.LegendMarkerTypeBar:
                i.setShape(QtCharts.QLegend.MarkerShape.MarkerShapeRotatedRectangle)
            else:
                i.setShape(QtCharts.QLegend.MarkerShape.MarkerShapeFromSeries)
        
        # 创建图表视图
        chart_view = QChartView(chart)
        chart_view.setRenderHint(QPainter.Antialiasing)
        
        # 设置布局
        layout = QVBoxLayout()
        layout.addWidget(chart_view)
        self.setLayout(layout)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MyWidget()
    window.show()
    sys.exit(app.exec())