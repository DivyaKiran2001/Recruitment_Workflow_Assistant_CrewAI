from crewai import Agent, Crew, Process, Task,LLM
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List
# If you want to run a snippet of code before or after the crew starts,
# you can use the @before_kickoff and @after_kickoff decorators
# https://docs.crewai.com/concepts/crews#example-crew-class-with-decorators

import os

llm = LLM(
    model="gemini/gemini-2.0-flash",
    temperature=0.7,
)

@CrewBase
class RecruitAssistant():
    """RecruitAssistant crew"""

    agents: List[BaseAgent]
    tasks: List[Task]

    # Learn more about YAML configuration files here:
    # Agents: https://docs.crewai.com/concepts/agents#yaml-configuration-recommended
    # Tasks: https://docs.crewai.com/concepts/tasks#yaml-configuration-recommended
    
    # If you would like to add tools to your agents, you can learn more about it here:
    # https://docs.crewai.com/concepts/agents#agent-tools
    @agent
    def candidate_sourcer(self) -> Agent:
        return Agent(
            config=self.agents_config['candidate_sourcer'],
            verbose=True,
            llm=llm
        )

    @agent
    def screener(self) -> Agent:
        return Agent(
            config=self.agents_config['screener'],
            verbose=True,
            llm=llm
        )

    # @agent
    # def email_generator(self) -> Agent:
    #     return Agent(
    #         config=self.agents_config['email_generator'],
    #         verbose=True,
    #         llm=llm
    #     )

    @agent
    def validator(self) -> Agent:
        return Agent(
            config=self.agents_config['validator'],
            verbose=True,
            llm=llm
        )

    @agent
    def top_candidates_selector(self) -> Agent:
        """
        Selects top 5 candidates from validated list and saves them to a Markdown file.
        """
        return Agent(
            config=self.agents_config['top_candidates_selector'],
            verbose=True,
            llm=llm,
            # You can include custom logic in your agent for writing the MD file
        )
    # Define tasks

    @task
    def fetch_candidates_task(self) -> Task:
        return Task(
            config=self.tasks_config['fetch_candidates']
        )

    @task
    def screen_candidates_task(self) -> Task:
        return Task(
            config=self.tasks_config['screen_candidates']
        )

    # @task
    # def generate_emails_task(self) -> Task:
    #     return Task(
    #         config=self.tasks_config['generate_emails']
    #     )

    @task
    def validate_task(self) -> Task:
        return Task(
            config=self.tasks_config['validate_outputs'],
        )

    @task
    def select_top_candidates_task(self) -> Task:
        """
        Task to select top 5 candidates and save as Markdown.
        """
        return Task(
            config=self.tasks_config['select_top_candidates'],
            
        )

    # Assemble the crew

    @crew
    def crew(self) -> Crew:
        """Creates the Recruitment Assistant crew"""
        return Crew(
            agents=self.agents,  # Automatically created by @agent decorator
            tasks=self.tasks,    # Automatically created by @task decorator
            process=Process.sequential,  # Or Process.hierarchical if needed
            verbose=True
        )