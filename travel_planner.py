from crewai import Agent, Task, Crew

city = input("Which city? ")

planner = Agent(
    role="Travel Planner",
    goal="Suggest three interesting places to visit in a city.",
    backstory="You are an experienced travel planner who helps first-time visitors explore cities with simple and useful travel suggestions.",
    verbose=True
)

task = Task(
    description="Suggest exactly 3 places to visit in {city}.",
    expected_output="A numbered list of exactly 3 places, with a short description and a useful travel tip for each place. Do not include an introduction or conclusion.",
    agent=planner
)

crew = Crew(agents=[planner], tasks=[task])

print(crew.kickoff(inputs={"city": city}))