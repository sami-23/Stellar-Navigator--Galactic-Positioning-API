from PyQt5.QtWidgets import QWidget, QVBoxLayout
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
import numpy as np

class VisualizationWindow(QWidget):
    def __init__(self, parent=None):
        super(VisualizationWindow, self).__init__(parent)
        self.figure = Figure()
        self.canvas = FigureCanvas(self.figure)
        self.layout = QVBoxLayout()
        self.layout.addWidget(self.canvas)
        self.setLayout(self.layout)
        self.plot_stars()

    def plot_stars(self):
        ax = self.figure.add_subplot(111, projection='3d')
        ax.clear()

        # Dummy data representing stars
        num_stars = 100
        x = np.random.rand(num_stars) * 100
        y = np.random.rand(num_stars) * 100
        z = np.random.rand(num_stars) * 100

        ax.scatter(x, y, z, c='yellow', marker='*')
        ax.set_xlabel('X Position')
        ax.set_ylabel('Y Position')
        ax.set_zlabel('Z Position')

        self.canvas.draw()