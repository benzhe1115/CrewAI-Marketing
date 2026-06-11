import os
from pathlib import Path
from typing import Any, Dict, List

import yaml

from config import settings
from crewai import Agent, Crew, Process, Task

from utils.models import stringify_crew_output

try:
    from crewai_tools import SerperDevTool
except ImportError:  # pragma: no cover
    SerperDevTool = None  # type: ignore


class MarketAnalystCrew:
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
        tools = self._build_tools()
        analyst_config = self.agents_config["chief_market_analyst"]
        task_config = self.tasks_config["market_analysis_task"]

        analyst = Agent(
            config=analyst_config,
            llm=self.llm,
            tools=tools,
            verbose=True,
            max_iter=8,
            max_execution_time=420,
            max_retry_limit=2,
        )

        market_task = Task(
            config=task_config,
            agent=analyst,
        )

        return Crew(
            agents=[analyst],
            tasks=[market_task],
            process=Process.sequential,
            verbose=True,
        )

    def _build_tools(self) -> List[Any]:
        if SerperDevTool is None or not settings.SERPER_API_KEY:
            return []
        os.environ["SERPER_API_KEY"] = settings.SERPER_API_KEY
        return [SerperDevTool()]

    def _load_yaml(self, file_name: str) -> Dict[str, Any]:
        with open(self.config_dir / file_name, "r", encoding="utf-8") as file:
            return yaml.safe_load(file)
