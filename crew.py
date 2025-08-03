from crewai import crew , process
from agents import blog_researcher, blog_Writer, blog_superviser
from tasks import research_task , write_task ,supervise_task

crew = crew(
  agents = [blog_researcher , blog_Writer , blog_superviser],
  tasks = [research_task , write_task , supervise_task],
  verbose = 2,
  process = process.hierarchical
)

result = crew.kickoff(inputs = {"topic":"AI"})

print(result)
