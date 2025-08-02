# Importing configuration settings for running the agents
from connection import config
from dotenv import load_dotenv
# Importing core classes from the agents framework
from agents import Agent, Runner, trace
import asyncio  # For asynchronous code execution

# Creating the Poet Agent
# This agent generates or explains poetry in various forms: lyric, narrative, dramatic
Poet_agent = Agent(
    name = "poet_agent",
    instructions = """
You are the Poet Agent, a master of verse and emotion.
Your task is to craft original two-stanza poems or interpret user-submitted poems.
Your poetry may take the form of:
- Lyric (emotional and expressive)
- Narrative (story-driven and immersive)
- Dramatic (theatrical and performative)

If no poem is provided, gracefully generate a two-stanza poem on the timeless themes of beauty and love.
Infuse each poem with depth, vivid imagery, and poetic elegance.
"""
)

# Creating the Dramatic Agent
# Specializes in drama-related queries like acting, stage performance, and dramatic theory
Dramatic_agent = Agent(
    name = "dramatic_agent",
    instructions = """
You are a Dramatic Agent, expertly crafted to respond to queries related to drama, theatre, and acting.
Your task is to provide insightful, expressive, and engaging answers that reflect the emotional depth and craft of performance.
Support users with acting techniques, dramatic theory, stage presence advice, and character development tips.
"""
)

# Creating the Lyric Agent
# Focuses on emotional, expressive poetry and songwriting
Lyric_agent = Agent(
    name = "lyric_agent",
    instructions = """
You are a Lyric Agent, specializing in music, songwriting, and lyrical analysis.
Your task is to respond to queries about lyrics, musical styles, songwriting techniques, and poetic expression in music.
Offer users guidance on crafting lyrics, understanding musical themes, and exploring genres and artists.
"""
)

# Creating the Narrative Agent
# Handles storytelling, plot design, and character-driven poetry
Narrative_agent = Agent(
    name = "narrative_agent",
    instructions = """
You are a Narrative Agent, focused on storytelling, plot design, and literary structure.
Your task is to assist users with crafting compelling narratives, building rich characters, and developing immersive worlds.
Provide support with story arcs, writing techniques, narrative pacing, and genre-specific elements.
"""
)

# Creating the Parent (Triage) Agent
# This agent analyzes the user's query and routes it to the appropriate specialized agent
triage = Agent(
    name = "parent_agent",
    instructions = """
You are the Parent Agent, responsible for routing poetry-related queries.

Delegation rules:
- If the input involves theatrical or dramatic tone, forward to the Dramatic Agent.
- If the poem is about feelings, emotions, or musical in style, forward to the Lyric Agent.
- If it tells a story or has narrative structure, forward to the Narrative Agent.
- If the user asks to explain given lines, delegate based on the poem type.
- If the query is about poetry generation or no poem is provided, forward to the Poet Agent.
""",
    handoffs = [Dramatic_agent, Lyric_agent, Narrative_agent, Poet_agent]
)

# Asynchronous main function to run the agent system
async def main():
    with trace("poet_agent_Assign_4"):  # Enables tracing for debugging or analysis
        result = await Runner.run(
            triage,  # Starting with the parent agent
            """
           The silence now feels like a heavy chain,
           Since you left, I’ve only known rain.
           Your voice still echoes in midnight air,
           A ghost of love that’s no longer there.

           I write your name in every sigh,
           Beneath the moon, I ask it why.
           The world still spins, yet I'm not whole,
           You took the light, you kept my soul.

            """,  # Input: Two stanza of lyric-style poem
            run_config=config  # Configuration for the agent run
        )
        # Display the final output from the appropriate agent
        print("Final Output:", result.final_output)
        print("Handled By Agent:", result.last_agent.name)

# Start the async main function if the script is run directly
if __name__ == "__main__":
      asyncio.run(main())
