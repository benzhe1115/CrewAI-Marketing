from pathlib import Path
from typing import Any, Dict, List

import yaml

import config  # noqa: F401 - initializes CrewAI storage env before importing crewai
from crewai import Agent, Crew, Process, Task

from utils.models import stringify_crew_output


class ContentCreatorCrew:
    def __init__(self, llm: Any):
        self.llm = llm
        self.config_dir = Path(__file__).parent / "config"
        self.agents_config = self._load_yaml("agents.yaml")
        self.tasks_config = self._load_yaml("tasks.yaml")

    def kickoff(self, input_data: Dict[str, Any]) -> str:
        input_data.setdefault("supplemental_domains", "无")
        crew = self._build_crew()
        output = crew.kickoff(inputs=input_data)
        return stringify_crew_output(output)

    def _build_crew(self) -> Crew:
        strategist = Agent(
            config=self.agents_config["marketing_strategist"],
            llm=self.llm,
            verbose=True,
            max_iter=6,
            max_execution_time=360,
            max_retry_limit=2,
        )
        creator = Agent(
            config=self.agents_config["creative_content_creator"],
            llm=self.llm,
            verbose=True,
            max_iter=6,
            max_execution_time=360,
            max_retry_limit=2,
        )

        tasks: List[Task] = [
            Task(config=self.tasks_config["project_understanding_task"], agent=strategist),
            Task(config=self.tasks_config["marketing_strategy_task"], agent=strategist),
            Task(config=self.tasks_config["campaign_idea_task"], agent=creator),
            Task(config=self.tasks_config["copy_creation_task"], agent=creator),
        ]

        return Crew(
            agents=[strategist, creator],
            tasks=tasks,
            process=Process.sequential,
            verbose=True,
        )

    def _load_yaml(self, file_name: str) -> Dict[str, Any]:
        with open(self.config_dir / file_name, "r", encoding="utf-8") as file:
            return yaml.safe_load(file)
