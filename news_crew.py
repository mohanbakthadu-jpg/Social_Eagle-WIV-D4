import os

from crewai import Agent, Task, Crew, Process
from crewai_tools import SerperDevTool
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Read API keys from environment variables
os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")
os.environ["SERPER_API_KEY"] = os.getenv("SERPER_API_KEY")

# Tool
search_tool = SerperDevTool()

# -----------------------------
# Agents
# -----------------------------

researcher = Agent(
    role="Technology News Researcher",
    goal="Find the most important technology news stories of today.",
    backstory=(
        "You are an expert technology analyst who tracks the latest "
        "developments in AI, software, cybersecurity, cloud computing, "
        "consumer technology, and startups. You always provide concise, "
        "well-structured findings."
    ),
    tools=[search_tool],
    verbose=True
)

writer = Agent(
    role="Newsletter Writer",
    goal="Turn research findings into a concise newsletter.",
    backstory=(
        "You are a professional newsletter editor known for turning "
        "research notes into short, engaging summaries. "
        "You never perform research yourself and only work from "
        "the information provided."
    ),
    tools=[],
    verbose=True
)

# -----------------------------
# Tasks
# -----------------------------

research_task = Task(
    description=(
        "Search the web and identify today's top 3 technology news stories. "
        "For each story provide:\n"
        "1. Headline\n"
        "2. One-sentence summary\n"
        "3. Source"
    ),
    expected_output=(
        "A clean list of exactly 3 technology news stories. "
        "Each item must contain:\n"
        "- Headline\n"
        "- One-sentence summary\n"
        "- Source"
    ),
    agent=researcher
)

writer_task = Task(
    description=(
        "Using the research findings provided in the context, create a "
        "newsletter consisting of EXACTLY 5 lines:\n"
        "Line 1: Newsletter title\n"
        "Line 2: Story 1 summary\n"
        "Line 3: Story 2 summary\n"
        "Line 4: Story 3 summary\n"
        "Line 5: Closing line"
    ),
    expected_output=(
        "Exactly 5 lines. "
        "Line 1 is a headline, lines 2-4 summarize one story each, "
        "and line 5 is a closing statement. No extra text."
    ),
    agent=writer,
    context=[research_task]  # Hand over researcher output
)

# -----------------------------
# Crew
# -----------------------------

crew = Crew(
    agents=[researcher, writer],
    tasks=[research_task, writer_task],
    process=Process.sequential,
    verbose=True
)

# -----------------------------
# Run
# -----------------------------

if __name__ == "__main__":
    result = crew.kickoff()
    print("\n===== FINAL NEWSLETTER =====\n")
    print(result)