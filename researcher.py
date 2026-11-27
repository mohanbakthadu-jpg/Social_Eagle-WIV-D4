researcher = Agent(
    role="Technology News Researcher",
    goal="Find today's top technology news.",
    backstory="Expert technology analyst.",
    tools=[search_tech_news],
    verbose=True
)