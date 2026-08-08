import re

# --- Mock Tools ---
def search_tool(query):
    """
    Simulates a search engine tool.
    In a real ReAct agent, this would be an actual API call to a search service.
    """
    print(f"\n[TOOL CALL: search('{query}')]")
    if "capital of France" in query.lower():
        return "Paris"
    elif "population of Paris" in query.lower():
        return "Approximately 2.1 million (city proper, 2023 estimate)"
    else:
        return "No relevant information found for that query."

# --- Mock LLM ---
def mock_llm_response(prompt_history):
    """
    Simulates an LLM's response following the ReAct pattern.
    This function's behavior is hardcoded to demonstrate the ReAct flow for a specific query.
    In a real ReAct agent, this would be an actual LLM API call (e.g., OpenAI, Anthropic).
    """
    print(f"\n--- LLM PROMPT SENT ---\n{prompt_history.strip()}\n--- END LLM PROMPT ---")

    # Determine the LLM's "state" based on what's in the history
    if "Observation: Paris" not in prompt_history:
        # First turn: LLM needs to find the capital
        llm_output = (
            "Thought: The user wants to know the population of the capital of France. "
            "To answer this, I first need to identify what the capital of France is. "
            "I will use the search tool to find this information.\n"
            "Action: search(\"capital of France\")"
        )
    elif "Observation: Approximately 2.1 million" not in prompt_history:
        # Second turn: LLM has the capital, now needs its population
        llm_output = (
            "Thought: I have identified the capital of France as Paris. "
            "Now, I need to find the population of Paris to answer the user's question. "
            "I will use the search tool again for this.\n"
            "Action: search(\"population of Paris\")"
        )
    else:
        # Third turn: LLM has all information, can provide the final answer
        llm_output = (
            "Thought: I have successfully identified the capital of France as Paris and "
            "found its population to be approximately 2.1 million. I can now formulate "
            "the final answer to the user's question.\n"
            "Final Answer: The population of the capital of France (Paris) is approximately 2.1 million."
        )

    print(f"\n--- LLM RESPONSE RECEIVED ---\n{llm_output.strip()}\n--- END LLM RESPONSE ---")
    return llm_output

# --- ReAct Agent Core ---
def react_agent_loop(initial_query, max_steps=5):
    """
    Executes the ReAct (Reasoning and Acting) agent loop.
    It simulates an agent interacting with an LLM and tools to solve a query.
    """
    # The prompt history accumulates thoughts, actions, and observations
    full_prompt_history = f"Question: {initial_query}\n"
    print(f"--- ReAct Agent Started ---\nInitial Query: '{initial_query}'")

    for step in range(max_steps):
        print(f"\n--- Agent Step {step + 1}/{max_steps} ---")

        # 1. Get LLM's next "Thought" or "Action"
        llm_output = mock_llm_response(full_prompt_history)

        # 2. Parse LLM's output for ReAct patterns
        thought_match = re.search(r"Thought: (.*)", llm_output)
        action_match = re.search(r"Action: (\w+)\(.*\)", llm_output)
        action_args_match = re.search(r"Action: \w+\((.*)\)", llm_output)
        final_answer_match = re.search(r"Final Answer: (.*)", llm_output, re.DOTALL)

        if thought_match:
            current_thought = thought_match.group(1).strip()
            print(f"Agent's Thought: {current_thought}")
            full_prompt_history += f"Thought: {current_thought}\n" # Add thought to history

        if action_match and action_args_match:
            tool_name = action_match.group(1)
            tool_args = action_args_match.group(1).strip().strip('"') # Extract args, remove quotes
            print(f"Agent's Action: Attempting to use tool '{tool_name}' with arguments '{tool_args}'")

            # 3. Execute the tool and get an "Observation"
            if tool_name == "search":
                observation = search_tool(tool_args)
            else:
                observation = f"Error: Unknown tool '{tool_name}'."
            
            print(f"[Observation]: {observation}")
            full_prompt_history += f"Observation: {observation}\n" # Add observation to history
        elif final_answer_match:
            final_answer = final_answer_match.group(1).strip()
            print(f"\n--- ReAct Agent Finished ---\nFinal Answer: {final_answer}")
            return final_answer
        else:
            print("Agent Error: LLM output did not contain a recognized Thought, Action, or Final Answer pattern.")
            break

    print("\n--- ReAct Agent Halted ---")
    print("Agent did not reach a final answer within the maximum allowed steps.")
    return None

# --- Main Execution ---
if __name__ == "__main__":
    # Define the query for the ReAct agent
    user_query = "What is the population of the capital of France?"
    
    # Run the ReAct agent loop
    react_agent_loop(user_query)
