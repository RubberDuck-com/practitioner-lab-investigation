from typing import Callable, List

Stage = Callable[[list], list]


class Pipeline:
    """An ordered list of stages. Each stage takes a list of records and returns one."""

    def __init__(self, name: str) -> None:
        self.name = name
        self.stages: List[Stage] = []

    def add(self, stage: Stage) -> "Pipeline":
        self.stages.append(stage)
        return self

    def run(self, records: list) -> list:
        for stage in self.stages:
            records = stage(records)
        return records
