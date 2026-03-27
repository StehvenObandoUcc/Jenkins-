class Node:
    """Node for the singly linked list (Pipeline)."""

    def __init__(self, stage_name: str) -> None:
        self.stage_name: str = stage_name
        self.status: str = "pending"  # pending | running | success | failed
        self.next: "Node | None" = None

    def __repr__(self) -> str:
        return f"Node({self.stage_name}, {self.status})"
