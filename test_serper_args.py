from crewai_tools import SerperDevTool

tool = SerperDevTool()

print(tool.args_schema.model_json_schema())