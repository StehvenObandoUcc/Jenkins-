class DeploymentStack:
    """LIFO Stack for successful deployment history. No .pop() used."""

    def __init__(self) -> None:
        self._data: list[dict[str, str]] = []
        self._top: int = -1

    def push(self, version: dict[str, str]) -> str:
        """Pushes a successfully deployed version onto the stack."""
        self._data = self._data + [version]
        self._top = self._top + 1
        return f"Version '{version['name']}' pushed to production stack."

    def pop(self) -> dict[str, str] | None:
        """Pops the last version (rollback). Implemented without .pop()."""
        if self.is_empty():
            return None
        version: dict[str, str] = self._data[self._top]
        new_list: list[dict[str, str]] = []
        i: int = 0
        while i < self._top:
            new_list = new_list + [self._data[i]]
            i = i + 1
        self._data = new_list
        self._top = self._top - 1
        return version

    def peek(self) -> dict[str, str] | None:
        """Returns the top version without removing it."""
        if self.is_empty():
            return None
        return self._data[self._top]

    def is_empty(self) -> bool:
        return self._top < 0

    def size(self) -> int:
        """Returns the number of deployed versions in the stack."""
        return self._top + 1

    def get_history(self) -> list[dict[str, str]]:
        """Returns the full history (top to bottom)."""
        result: list[dict[str, str]] = []
        i: int = self._top
        while i >= 0:
            result = result + [self._data[i]]
            i = i - 1
        return result
