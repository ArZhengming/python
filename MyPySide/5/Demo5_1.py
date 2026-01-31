import sys
from PySide6.QtWidgets import (QApplication,QWidget,QDialog,QPushButton,QMenuBar,
QLabel,QGridLayout,QListWidget,QTextBrowser,QVBoxLayout,QHBoxLayout,QFileDialog)
from PySide6.QtCore import Qt

class MyDialog(QDialog):
    def __init__(self,parent=None):
        super().__init__(parent)
        self.setupUi()

    def setupUi(self):
        label1=QLabel("选修课科目")
        label2=QLabel("已选科目")
        self.listWidget_available=QListWidget()
        self.listWidget_selected=QListWidget()
        btn_ok=QPushButton("确定")
        btn_cancel=QPushButton("取消")
        H=QHBoxLayout()
        H.addStretch(1)
        H.addWidget(btn_ok)
        H.addWidget(btn_cancel)

        grid=QGridLayout(self)
        grid.addWidget(label1,0,0)
        grid.addWidget(label2,0,1)
        grid.addWidget(self.listWidget_available,1,0)
        grid.addWidget(self.listWidget_selected,1,1)
        grid.addLayout(H,2,0,1,2)

        class_available=["语文 0","数学 1","物理 2","化学 3","地理 4","历史 5",
                        "生物 6","哲学 7","测量 8"]
        self.listWidget_available.addItems(class_available)
        for i in range(self.listWidget_available.count()):
            item=self.listWidget_available.item(i)
            item.setData(Qt.UserRole,i)
        self.listWidget_available.itemClicked.connect(self.listWidget_available_clicked)
        self.listWidget_selected.itemClicked.connect(self.listWidget_selected_clicked)
        btn_ok.clicked.connect(self.btn_ok_clicked)
        btn_cancel.clicked.connect(self.btn_cancel_clicked)

    def listWidget_available_clicked(self,item):
        row=self.listWidget_available.row(item)
        self.listWidget_available.takeItem(row)
        i=item.data(Qt.UserRole)
        for j in range(self.listWidget_selected.count()):
            if i<self.listWidget_selected.item(j).data(Qt.UserRole):
                self.listWidget_selected.insertItem(j,item)
        self.listWidget_selected.addItem(item)

    def listWidget_selected_clicked(self,item):
        row=self.listWidget_selected.row(item)
        self.listWidget_selected.takeItem(row)
        i=item.data(Qt.UserRole)
        for j in range(self.listWidget_available.count()):
            if i<self.listWidget_available.item(j).data(Qt.UserRole):
                self.listWidget_available.insertItem(j,item)
        self.listWidget_available.addItem(item)

    def btn_ok_clicked(self):
        self.setResult(QDialog.Accepted)
        self.setVisible(False)

    def btn_cancel_clicked(self):
        self.setResult(QDialog.Rejected)
        self.setVisible(False)

class MyWindow(QWidget):
    def __init__(self,parent=None):
        super().__init__(parent)
        self.widget_setupUi()

    def widget_setupUi(self):
        menuBar=QMenuBar(self)
        file_menu=menuBar.addMenu("文件(&F)")
        act_selection=file_menu.addAction("选修课(&C)")
        act_save=file_menu.addAction("保存(&S)")
        file_menu.addSeparator()
        act_exit=file_menu.addAction("退出(&E)")
        self.textBrowser=QTextBrowser(self)

        V=QVBoxLayout(self)
        V.addWidget(menuBar)
        V.addWidget(self.textBrowser)
        
        act_selection.triggered.connect(self.act_selection_triggered)
        act_save.triggered.connect(self.act_save_triggered)
        act_exit.triggered.connect(self.close)

    def act_selection_triggered(self):
        dialog=MyDialog(self)
        if dialog.exec():
            n=dialog.listWidget_selected.count()
            text="你选择选修课是："
            if n>0:
                for i in range(n):
                    text=text+" "+dialog.listWidget_selected.item(i).text()
                self.textBrowser.append(text)
            else:
                self.textBrowser.append("你没有选择任何选修课！")

    def act_save_triggered(self):
        pass

if __name__=="__main__":
    app=QApplication(sys.argv)
    window=MyWindow()
    window.show()
    sys.exit(app.exec())