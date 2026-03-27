from src.data_structures.nodo import Node


class PipelineLinkedList:
    """Singly linked list representing the CI/CD pipeline.
    Stages: Checkout -> Install -> Linter -> Tests -> Deploy
    """

    STAGES: list[str] = ["Checkout", "Install", "Linter", "Tests", "Deploy"]

    def __init__(self) -> None:
        self.head: Node | None = None
        self.current_node: Node | None = None
        self._build_pipeline()

    def _build_pipeline(self) -> None:
        """Builds the linked list with the 5 stages."""
        previous: Node | None = None
        for name in self.STAGES:
            new_node: Node = Node(name)
            if previous is None:
                self.head = new_node
            else:
                previous.next = new_node
            previous = new_node
        self.current_node = self.head

    def start(self) -> str:
        """Marks the first node as running."""
        if self.head is not None:
            self.head.status = "running"
            self.current_node = self.head
            return f"Pipeline started at stage '{self.head.stage_name}'."
        return "Pipeline is empty."

    def advance_stage(self) -> str:
        """Advances to the next stage. Returns a message of what happened."""
        if self.current_node is None:
            return "Pipeline already completed."

        self.current_node.status = "success"
        completed_name: str = self.current_node.stage_name

        if self.current_node.next is not None:
            self.current_node = self.current_node.next
            self.current_node.status = "running"
            return f"Stage '{completed_name}' completed. Now running '{self.current_node.stage_name}'."
        else:
            self.current_node = None
            return f"Stage '{completed_name}' completed. Pipeline FINISHED successfully."

    def can_rollback_stage(self) -> bool:
        """Returns True when the running pipeline can move back one stage."""
        return self.current_node is not None and self.current_node is not self.head

    def rollback_stage(self) -> str:
        """Moves the running pipeline back to the previous stage."""
        if self.current_node is None:
            return "No active pipeline stage is running."
        if self.current_node is self.head:
            return "Pipeline is already at the first stage."

        previous: Node | None = self.head
        while previous is not None and previous.next is not self.current_node:
            previous = previous.next

        if previous is None:
            return "Could not locate the previous pipeline stage."

        rolled_back_name: str = self.current_node.stage_name
        self.current_node.status = "pending"
        previous.status = "running"
        self.current_node = previous
        return f"Returned from '{rolled_back_name}' to '{previous.stage_name}'."

    def is_complete(self) -> bool:
        return self.current_node is None

    def current_stage_name(self) -> str | None:
        """Returns the current running stage name."""
        if self.current_node is None:
            return None
        return self.current_node.stage_name

    def current_stage_index(self) -> int:
        """Returns the index of the current running stage, or -1 if complete."""
        if self.current_node is None:
            return -1

        index: int = 0
        node: Node | None = self.head
        while node is not None:
            if node is self.current_node:
                return index
            node = node.next
            index = index + 1
        return -1

    def get_stages(self) -> list[dict[str, str]]:
        """Returns a list of dicts with name and status of each stage."""
        result: list[dict[str, str]] = []
        node: Node | None = self.head
        while node is not None:
            result = result + [{"name": node.stage_name, "status": node.status}]
            node = node.next
        return result

    def reset(self) -> None:
        """Resets the pipeline for reuse."""
        self._build_pipeline()
