import sys
import cv2

from PyQt5 import uic
from PyQt5.QtWidgets import (
    QApplication,
    QMainWindow,
    QFileDialog,
    QGraphicsScene
)
from PyQt5.QtGui import QPixmap, QImage


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        uic.loadUi("D:/DEPI/Amit/Amit/computer_vision/Tasks/Task_1/main.ui", self)

        self.scene = QGraphicsScene(self)
        self.imageView.setScene(self.scene)

        self.image = None
        self.cannyImage = None
        self.imagePath = ""

        self.uploadBtn.clicked.connect(self.openImage)
        self.cannyBtn.clicked.connect(self.applyCanny)
        self.infoBtn.clicked.connect(self.showInfo)
        self.predictBtn.clicked.connect(self.predict)

    # ===============================
    # Upload Image
    # ===============================

    def openImage(self):

        fileName, _ = QFileDialog.getOpenFileName(
            self,
            "Open Image",
            "",
            "Images (*.png *.jpg *.jpeg *.bmp)"
        )

        if fileName:

            self.imagePath = fileName

            self.pathText.setText(fileName)

            self.image = cv2.imread(fileName)

            self.displayImage(self.image)

    # ===============================
    # Display Image
    # ===============================

    def displayImage(self, img):

        if len(img.shape) == 2:

            height, width = img.shape

            qImg = QImage(
                img.data,
                width,
                height,
                width,
                QImage.Format_Grayscale8
            )

        else:

            height, width, channel = img.shape

            qImg = QImage(
                img.data,
                width,
                height,
                channel * width,
                QImage.Format_RGB888
            ).rgbSwapped()

        pixmap = QPixmap.fromImage(qImg)

        self.scene.clear()

        self.scene.addPixmap(pixmap)

        self.imageView.fitInView(
            self.scene.itemsBoundingRect()
        )

    # ===============================
    # Canny Edge Detection
    # ===============================

    def applyCanny(self):

        if self.image is None:
            return

        gray = cv2.cvtColor(
            self.image,
            cv2.COLOR_BGR2GRAY
        )

        self.cannyImage = cv2.Canny(
            gray,
            100,
            200
        )

        self.displayImage(self.cannyImage)

    # ===============================
    # Image Information
    # ===============================

    def showInfo(self):

        if self.image is None:
            return

        height, width = self.image.shape[:2]

        self.shapeText.setText(str(self.image.shape))

        self.dimensionText.setText(f"{width} x {height}")

        self.pathText.setText(self.imagePath)

    # ===============================
    # Predict
    # ===============================

    def predict(self):

        if self.image is None:
            return

        model = self.modelCombo.currentText()

        print("Selected Model :", model)


# ====================================

if __name__ == "__main__":

    app = QApplication(sys.argv)

    window = MainWindow()

    window.show()

    sys.exit(app.exec_())