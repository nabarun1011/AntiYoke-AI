"""Main application window."""

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QLabel,QMainWindow


class MainWindow(QMainWindow):
    """Main application QT window."""
    
    def __init__(self)->None:
        #Initialize parent QMainWindow
        super().__init__()
        
        
        #Set title and window size
        self.setWindowTitle("AntiYoke")
        self.resize(1280,720)
        
        placeholder = QLabel("AntiYoke is a work in progress.")
        placeholder.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        self.setCentralWidget(placeholder)