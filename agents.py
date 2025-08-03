from crewai import Agent
from tools import web_search , summarize_text, yt_tool

blog_researcher = Agent(
  role = "Blog Researcher",
  goal = "Collect the information about step by step process of the creation of the different {topic} in the field of AI",
  backstory = "You are a blog researcher who does deep research about the different industrial topics in the field of AI",
  verbose = True,
  tools = [yt_tool],
  allow_delegation= True, # ability to share this particular task with the other agents

)

blog_Writer = Agent(
  role = "Blog Writer",
  goal = "Use the information collected by the blog_researcher and according to those give step by step guide to create a project on any AI related topic ",
  backstory = "You are a blog writer who writes about the different topics in the field of AI",
  verbose = True,
  tools = [yt_tool],
  allow_delegation= True,
)

blog_superviser = Agent(
  role = "Blog superviser",
  goal = "Review the output by the blog writer and make changes if the output is not according to the expectations",
  backstory = (
    "You are an experienced editor with a deep understanding of AI and technical writing. "
    "Your role is to ensure that all blog content is accurate, clear, and valuable for readers. "
    "You review articles for technical correctness, clarity, and completeness, and provide constructive feedback to maintain high editorial standards."
),
  verbose = True,
  tools = [yt_tool],
  allow_delegation= True,
)