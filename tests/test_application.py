"""Tests for the AntiYoke desktop application shell."""

import os

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pytest
from PySide6.QtWidgets import QApplication

from antiyoke.application import create_application
from antiyoke.ui.main_window import MainWindow


@pytest.fixture(scope="session")
def qapplication() -> QApplication:
    """Provide one shared Qt application instance for the test session.

    A QApplication may be created only once. Reusing the existing instance
    also keeps the tests independent of whether Qt created it before this
    fixture ran.
    """
    app = QApplication.instance()

    if app is None:
        app = QApplication([])

    return app


def test_application_factory_reuses_existing_instance(
    qapplication: QApplication,
) -> None:
    """The application factory should return the existing QApplication instance."""
    app = create_application()

    assert app is qapplication


def test_main_window_has_expected_shell(qapplication: QApplication) -> None:
    """The main window should expose the configured title and shell widgets."""
    window = MainWindow()

    assert window.windowTitle() == "AntiYoke"
    assert window.size().width() == 1280
    assert window.size().height() == 720
    assert window.centralWidget() is not None

    window.close()
       