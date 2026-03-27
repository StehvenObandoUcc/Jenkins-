class JobQueue:
    """FIFO Queue implemented manually. No queue, collections, or .pop(0)."""

    def __init__(self) -> None:
        self._data: list[dict[str, str | int]] = []
        self._front: int = 0

    def enqueue(self, job: dict[str, str | int]) -> str:
        """Adds a job to the back of the queue."""
        self._data = self._data + [job]
        return f"Job '{job['name']}' added to the queue."

    def dequeue(self) -> dict[str, str | int] | None:
        """Removes and returns the job at the front of the queue."""
        if self.is_empty():
            return None
        job: dict[str, str | int] = self._data[self._front]
        self._front = self._front + 1
        if self._front > 10:
            self._data = self._data[self._front:]
            self._front = 0
        return job

    def is_empty(self) -> bool:
        return self._front >= len(self._data)

    def size(self) -> int:
        return len(self._data) - self._front

    def get_waiting_jobs(self) -> list[dict[str, str | int]]:
        """Returns the jobs currently waiting (without removing them)."""
        return self._data[self._front:]
