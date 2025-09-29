import sys
from PyQt5.QtWidgets import QApplication, QMainWindow
from visualization_window import VisualizationWindow

class StellarNavigator(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Stellar Navigator: Galactic Positioning API")
        self.setGeometry(100, 100, 1200, 800)
        self.visualization_window = VisualizationWindow(self)
        self.setCentralWidget(self.visualization_window)

def main():
    app = QApplication(sys.argv)
    navigator = StellarNavigator()
    navigator.show()
    sys.exit(app.exec_())

if __name__ == '__main__':
    main()