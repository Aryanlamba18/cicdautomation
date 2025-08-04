from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List
from .tools.git_clone_tool import GitRepoClonerTool
from crewai_tools import FileReadTool, FileWriterTool
import os
from langchain_community.tools import ShellTool # <--- IMPORT THIS
from .tools.shell_tools import ShellTool
from .tools.file_tools import ReadFileTool, WriteFileTool


@CrewBase
class CicdAutomation():
    """CicdAutomation crew"""

    agents: List[BaseAgent]
    tasks: List[Task]

    @agent
    def code_manager(self) -> Agent:
        return Agent(
            config=self.agents_config['code_manager'], # type: ignore[index]
            tools=[GitRepoClonerTool()],
            verbose=True
        )

    @agent
    def code_runner(self)->Agent:
        return Agent(
            config=self.agents_config['code_runner'],
            verbose=True,
            allow_code_execution=True,
            code_execution_mode='safe',
            max_execution_time=240,
            max_retry_limit=3,
            tools=[
                ShellTool(),ReadFileTool(),WriteFileTool()
            ],
            max_iter=5,
            max_rpm=15   
            )
    
    @agent
    def code_correction_agent(self)->Agent:
        return Agent(
            config=self.agents_config['code_correction_agent'],
            verbose=True,
            # tools=self.get_mcp_tools("read_file","write_file","edit_file",)
            tools=[FileReadTool(),FileWriterTool()],
            # allow_code_execution=True,
            # code_execution_mode='safe',
            # max_execution_time=240,
            # max_retry_limit=3
        )

    @agent
    def code_rechecker_agent(self)->Agent:
        return Agent(
            config=self.agents_config['code_rechecker_agent'],
            verbose=True,
            allow_code_execution=True,
            code_execution_mode='safe',
            max_execution_time=240,
            max_retry_limit=3,
            tools=[FileReadTool(),FileWriterTool(),ShellTool()],
            max_iter=15,
            max_rpm=5
        )

    @task
    def clone_code_task(self) -> Task:
        return Task(
            config=self.tasks_config['clone_code_task'], # type: ignore[index]
        )

    @task
    def code_running_task(self) ->Task:
        return Task(
            config=self.tasks_config['code_running_task'],
        )

    @task
    def code_correction_task(self)->Task:
        return Task(
            config=self.tasks_config['code_correction_task']
        )
    
    @task
    def code_rechecking_task(self)->Agent:
        return Task(
            config=self.tasks_config['code_rechecking_task']
        )

    @crew
    def crew(self) -> Crew:
        """Creates the CicdAutomation crew"""

        return Crew(
            agents=self.agents, # Automatically created by the @agent decorator
            tasks=self.tasks, # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,
            # process=Process.hierarchical, # In case you wanna use that instead https://docs.crewai.com/how-to/Hierarchical/
        )
