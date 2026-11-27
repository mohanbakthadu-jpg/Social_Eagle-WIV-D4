from crewai_tools import SerperDevTool
from dotenv import load_dotenv

load_dotenv()

serper_tool = SerperDevTool()

def search_news(query: str):
    return serper_tool._run(search_query=query)

topic = input("Enter a search topic: ")

result = search_news(topic)

print("\nSearch Results:\n")
print(result)