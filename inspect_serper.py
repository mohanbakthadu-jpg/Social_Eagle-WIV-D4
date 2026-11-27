from crewai_tools import SerperDevTool
import inspect

tool = SerperDevTool()

print(inspect.signature(tool._run))
