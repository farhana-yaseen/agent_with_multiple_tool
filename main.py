from agents import Runner, set_tracing_disabled
from my_agents.general_agent import agent

set_tracing_disabled(True)

prompt = input("Enter your Question: ")

result = Runner.run_sync(starting_agent = agent, input = prompt)

print(result.final_output)

