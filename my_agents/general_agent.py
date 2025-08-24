
from agents import Agent, ModelSettings
from configuration.config import MODEL
from my_tools.weather_tool import get_weather
from my_tools.math_tools import addition


agent = Agent(
    name = "General Agent",
    instructions="You are a helpful General Agent.",
    model = MODEL,
    tools = [get_weather, addition],
 
    # let agent choose the correct tool based on user input.
    model_settings = ModelSettings(tool_choice = "auto")
)
