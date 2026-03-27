class AgentsArray:
    """Fixed array of 4 agents/servers.
    Indices: 0=Ubuntu, 1=Windows, 2=macOS, 3=Alpine
    Uses [None]*4 and modifies by index. NO .append() or .pop().
    """

    NAMES: list[str] = ["Ubuntu", "Windows", "macOS", "Alpine"]

    def __init__(self) -> None:
        self.servers: list[str | None] = [None] * 4

    def find_free(self) -> int:
        """Returns the index of the first free server, or -1 if none."""
        index: int = 0
        while index < 4:
            if self.servers[index] is None:
                return index
            index = index + 1
        return -1

    def assign_job(self, index: int, job_name: str) -> str:
        """Assigns a job to the server at the given index."""
        if index < 0 or index >= 4:
            return "Invalid server index."
        if self.servers[index] is not None:
            return f"Server {self.NAMES[index]} is already busy."
        self.servers[index] = job_name
        return f"Job '{job_name}' assigned to server {self.NAMES[index]}."

    def release_server(self, index: int) -> str:
        """Releases a server by its index."""
        if index < 0 or index >= 4:
            return "Invalid server index."
        job_name: str | None = self.servers[index]
        self.servers[index] = None
        return f"Server {self.NAMES[index]} released (had '{job_name}')."

    def get_status(self) -> list[dict[str, str]]:
        """Returns a list with the status of each server."""
        result: list[dict[str, str]] = []
        index: int = 0
        while index < 4:
            srv_name: str = self.NAMES[index]
            job: str | None = self.servers[index]
            status: str = "Free" if job is None else f"Running: {job}"
            result = result + [{"server": srv_name, "status": status, "job": job if job else ""}]
            index = index + 1
        return result
