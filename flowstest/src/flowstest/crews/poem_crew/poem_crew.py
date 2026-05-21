from crewai import Agent, Crew, Process, Task, LLM
from crewai.project import CrewBase, agent, crew, task
import os

minimax_llm = LLM(
    model="openai/MiniMax-M2.7",
    base_url="https://api.minimax.chat/v1",
    api_key=os.environ.get("OPENAI_API_KEY", "sk-cp-rtu6VnRWzLRH0INYwYdAZ-2XycfSjDfpnexczSyctAugQxAtALYJhRW1quLRdqHLG6KLeErGYlb_GQSjd5ToscOM5NXkdzARCY6jMbCPsuwC4EcuYVt0TAo"),
)

@CrewBase
class PoemCrew():
	"""Poem Crew"""

	agents_config = 'config/agents.yaml'
	tasks_config = 'config/tasks.yaml'

	@agent
	def poem_writer(self) -> Agent:
		return Agent(
			config=self.agents_config['poem_writer'],
			llm=minimax_llm,
		)

	@task
	def write_poem(self) -> Task:
		return Task(
			config=self.tasks_config['write_poem'],
		)

	@crew
	def crew(self) -> Crew:
		"""Creates the Research Crew"""
		return Crew(
			agents=self.agents, # Automatically created by the @agent decorator
			tasks=self.tasks, # Automatically created by the @task decorator
			process=Process.sequential,
			verbose=True,
		)
