"""GNOME Shell status bridge for Nova.

Nova itself does not create a window. This module writes the current state
to a small runtime file consumed by the GNOME Shell extension.
"""

from __future__ import annotations

import json
import os
import tempfile
from pathlib import Path


class NovaUI:
    VALID_STATES = {"standby", "listening", "working", "completed"}

    def __init__(self) -> None:
        runtime_dir = Path(
            os.environ.get("XDG_RUNTIME_DIR", str(Path.home() / ".cache"))
        )
        self.state_dir = runtime_dir / "nova"
        self.state_file = self.state_dir / "status.json"
        self.state_dir.mkdir(parents=True, exist_ok=True)
        self.set_standby()

    def _write_state(self, state: str) -> None:
        if state not in self.VALID_STATES:
            raise ValueError(f"Invalid Nova UI state: {state}")

        payload = {"state": state}

        fd, temp_name = tempfile.mkstemp(
            prefix=".status-",
            suffix=".tmp",
            dir=self.state_dir,
            text=True,
        )

        try:
            with os.fdopen(fd, "w", encoding="utf-8") as file:
                json.dump(payload, file)
                file.flush()
                os.fsync(file.fileno())

            os.replace(temp_name, self.state_file)
        finally:
            try:
                os.unlink(temp_name)
            except FileNotFoundError:
                pass

    def set_standby(self) -> None:
        self._write_state("standby")

    def set_listening(self, text: str = "") -> None:
        self._write_state("listening")

    def set_user_text(self, text: str) -> None:
        self._write_state("listening")

    def set_working(self) -> None:
        self._write_state("working")

    def set_completed(self, text: str = "") -> None:
        self._write_state("completed")

    # Compatibility methods for any old code paths.
    def set_nova_text(self, text: str) -> None:
        self._write_state("working")

    def clear_subtitle(self) -> None:
        self._write_state("working")

    def run(self) -> None:
        # Intentionally empty. GNOME Shell owns the visible UI.
        return
