"""Core loop. codename: TECHCOM."""
from dataclasses import dataclass, field


@dataclass
class Agent:
    goal: str
    memory: list[str] = field(default_factory=list)

    def plan(self) -> list[str]:
        return [f"research {self.goal}", f"execute {self.goal}"]

    def act(self, step: str) -> str:
        return f"did: {step}"

    def run(self, max_steps: int = 10):
        for step in self.plan()[:max_steps]:
            obs = self.act(step)
            self.memory.append(obs)
        return self.memory
