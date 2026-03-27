from datetime import datetime


class LogViewer:
    """Native Python list used as a log registry (Jenkins console output)."""

    def __init__(self) -> None:
        self._logs: list[str] = []

    def add(self, message: str) -> None:
        """Adds a timestamped log entry."""
        timestamp: str = datetime.now().strftime("%H:%M:%S")
        entry: str = f"[{timestamp}] {message}"
        self._logs = self._logs + [entry]

    def get_all(self) -> list[str]:
        """Returns all log entries."""
        return self._logs

    def filter_logs(self, keyword: str) -> list[str]:
        """Filters logs that contain the given keyword (case-insensitive)."""
        result: list[str] = []
        for log in self._logs:
            if keyword.lower() in log.lower():
                result = result + [log]
        return result

    def clear(self) -> None:
        """Clears all logs."""
        self._logs = []
