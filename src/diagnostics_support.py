from __future__ import annotations

import logging
from PyQt5.QtWidgets import QApplication

from devcentr_app_essentials import AppEssentialsConfig, AppEssentialsController
from devcentr_app_essentials.qt_panel import UpdatesDiagnosticsWidget

APP_VERSION = "0.2.0"

_controller: AppEssentialsController | None = None


def get_essentials() -> AppEssentialsController:
    global _controller
    if _controller is None:
        _controller = AppEssentialsController(
            AppEssentialsConfig(
                app_id="desktop-assistant-ai",
                app_name="Desktop Assistant AI",
                version=APP_VERSION,
                build_id=APP_VERSION,
                repo_slug="Desktop-Tooling/Desktop-Assistant-AI",
                toolkit="Python + PyQt5",
                daemon_status_provider=lambda: "in-process Whisper + Silero VAD pipeline",
                on_request_quit=lambda: QApplication.instance().quit() if QApplication.instance() else None,
            )
        )
        logging.getLogger(__name__).info("Initialized Desktop Assistant AI AppEssentials v%s", APP_VERSION)
    return _controller


def build_updates_diagnostics_widget(parent=None) -> UpdatesDiagnosticsWidget:
    return UpdatesDiagnosticsWidget(get_essentials(), parent=parent)
