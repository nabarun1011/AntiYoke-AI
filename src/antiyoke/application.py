'''Main Application Creation and Startup'''

import sys

from collections.abc import Sequence
from PySide6.QtWidgets import QApplication
from antiyoke.ui.main_window import MainWindow

def create_application(
    argv: Sequence[str] | None = None,
) -> QApplication:
    # Create the Qt application reusing an existing instance if one exists

    app = QApplication.instance()

    if app is None:
        arguments= sys.argv if argv is None else list(argv)
        app=QApplication(arguments)
        
    return app
   
   
def main(argv: Sequence[str] | None=None)->int:
    '''Start the application and run GUI event loop'''
    
    app=create_application()
    
    window = MainWindow()
    window.show()
    
    return app.exec()
    
        