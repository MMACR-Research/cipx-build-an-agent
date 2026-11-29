# Copyright © 2026 Monica Mae C. Ragaza for original documentation and code in this file.
# All rights reserved. Shared for coursework review only. To request permission, open an
# issue in this repository.
#
# Starting point: Stanford Code in Place X (CiPX) "Build an Agent" assignment. Text and 
# structure supplied by the assignment remain Stanford's and are marked "From assignment 
# handout" where copied.
# 
# AI assistance (Claude): guidance, review and teaching examples.
# 
# Attributions: one line marked "Claude's code"; one clause marked "Claude's code"; one sentence
# marked "Claude's text"; Python features Claude named in guidance (including the InvalidOperation
# standard-library call) are listed in AI-NOTES.md.
# 
# Code marked "Enhancement", "Assignment spec", "Assignment suggestion" and "Inferred" are the 
# author's. Code without a marker, and documentation in comments and docstrings, is the author's.
# Prompt text and tool descriptions carry their own markers.


### LIBRARY CALLS

# From assignment handout (code)
import json
from ai import call_gpt

# Enhancement: ABT_INST.py is implemented for A/B Testing of different Instructions
#              As of this build (baseline v2), FORMAT, TODO_PERSONALITY, and FINANCE_PERSONALITY 
#              are called by main.py and scratch.py *_ACTIVE sets the active version of instructions
#              for each definition.
from ABT_INST import FORMAT, TODO_PERSONALITY, FINANCE_PERSONALITY   

""" FORMAT describes the JSON structure expected from AI's response. This applies to all agents.
        When AI talks to the user, response returned is: 
            {"type": "response_to_human", "message": "..."}
        When AI tries to access a tool, response returned is:
            {"type": "tool_call_request", "tool_name": "...", "tool_parameters": {...}}"
    Each agent has its own personality: TODO_PERSONALITY, FINANCE_PERSONALITY   
"""

# Enhancement: Used "decimal" library for FINANCE_AGENT operations
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP


### PLAIN CONSTANTS

INDENT = "    "     # Carried over from earlier CiPX assignments

# From assignment handout (code)
MAX_TOOL_CALLS = 5      # Cap the number of calls to use a tool function

# Enhancement: A DEBUG switch; Activates display of messages/agent working lists 
#              before/after an operation is made.
DEBUG = False


### AGENT WORKING LISTS

# For TODO_AGENT; Assignment spec
todos = []

# For FINANCE_AGENT; Assignment suggestion
expenses = []


### HELPER FUNCTIONS

# Assignment spec
def make_message(role, content):
    """ Makes one message dictionary """
    return {"role": role, "content": content}   # return 1 message dictionary

# Assignment spec
def format_messages(messages):
    """ Converts a structured list of message dictionaries into a single string 
        sent to call_gpt()
    Args:
        messages: list of dictionaries; 1 message = 1 dictionary in 'messages' list
    Returns:
        Single (long) string; all messages are returned in string form each AI call.
    Insight:
        [Proposed, unverified] BP-C01 suggests sending the `messages` list as-is.
        This function is kept as the assignment specifies, for learning purposes.
        See BEST-PRACTICES.md.
    """
    # First entry is always the instructions
    textarea = f"Instructions: {messages[0]["content"]}\n\n"
    for chat in messages[1:]:                                 
        if chat["role"] == "tool":  # If message is from "tool", message should start with "Tool result"  
            prefix = "Tool result"
        else:
            prefix = chat["role"].capitalize()  # Else, use specified role (ex. "user", "assistant")
        textarea += f"{prefix}: {chat["content"]}\n"
    return textarea + "Assistant:"  # Append "Assistant:" at the end of the message (adapted from Week 6 Chatbot assignment)
                                                    
# Enhancement: Used in DEBUG mode for reading shortened messages.
#              Adapted from format_messages(); repurposed for debugging.
def debug_mode_messages(messages):
    """ Shortens long texts displayed """
    textarea = f"Instructions: {messages[0]["content"][:30]}...\n"   # First entry shortened to 30 characters + "...\n"
    for chat in messages[1:]:
        if chat["role"] == "tool":
            prefix = "Tool result"
        else:
            prefix = chat["role"].capitalize()
        textarea += f"{prefix}: {chat["content"][:100]}...\n"    # Each succeeding entry shortened to 100 characters + "...\n"
    return textarea + "Assistant:"

# Enhancement: Utility to check if JSON parameters passed by AI are valid
def is_correct_structure(parameters, keys_list):
    """ Checks JSON dictionary parameters against expected keys
    Args:
        parameters: 1 JSON dictionary entry; format of AI's returned response
        keys_list: list of expected keywords
    Returns:
        True or False
    """
    # First check: Determine if 'parameters' is a dictionary
    is_a_dict = isinstance(parameters, dict)
    if not is_a_dict:
       return False
    # Second check: Determine if keys exist in the dictionary
    keys_exist = all(key in parameters for key in keys_list)
    if not keys_exist:
       return False
    # When both checks pass, return True; run_agent() or tool function performs its operation
    return True

### AGENT STATE FUNCTIONS
# Enhancements: The "state" functions and the "show_state" parameter in *_AGENTS
""" The original parameters of an agent dictionary (ex. TODO_AGENT) are: name, personality, and tools.
    The "show_state" parameter was added to reference a simple function called during DEBUG mode.
    Both TODO_AGENT and FINANCE_AGENT have this parameter, and each references 1 function:
        show_todos() and show_expenses() respectively. Its only function is to return the working list of an 
        active agent if it has any. It returns the list in string form, but keeping its dictionary structure 
        intact so we can review the parameters and values as tool calls are made.
    The "show_state" parameter is not required for the agent dictionaries, or any dictionary.   
"""
def show_todos():      
    # Directly converts todos list to string. If TODO_AGENT is active, "show_state" references show_todos()     
    # return str(todos) 
    return "\n".join(str(t) for t in todos) 

def show_expenses():            
    # Directly converts expenses list to string. If FINANCE_AGENT is active, "show_state" references show_expenses() 
    # return str(expenses)
    return "\n".join(str(e) for e in expenses) 

### TOOL FUNCTIONS
""" Enhancement: Error-handling logic & structure applied to tool functions.
    - Error messages are used to reiterate instructions to AI when it calls a tool incorrectly (i.e. wrong parameters)
    - is_correct_structure() makes the essential check for valid parameters before allowing the tool to process the parameters.
    - Checking correctness of values returned belongs in the tool function. If it passes, perform the action, else return error.
"""

##### TODO_AGENT TOOLS

# Assignment spec 
def add_todo(parameters):
    """ AI calls this function to add a task in 'todos' list.
    Args:
        parameters: 1 JSON dictionary entry; expects 2 parameters: "task", "priority"
    Returns:
        String message; ex. "Added: buy milk (low)" or err_msg
    """
    err_msg = "Failed to add in Todos list. Reply exactly: {\"type\": \"tool_call_request\", \"tool_name\": \"add_todo\", \"tool_parameters\": {\"task\": \"...\", \"priority\": \"high\" or \"low\"}}\nWhere '...' is replaced with 1 specific task."
    if is_correct_structure(parameters, ["task", "priority"]):
        todos.append(parameters)
        return f"Added: {parameters["task"]} ({parameters["priority"]})"
    return err_msg

# Assignment spec
def list_todos(parameters): 
    """ Converts todos list into a single string sent to call_gpt()
    Returns:
        String of numbered todo items; ex. "1. buy milk (low)\n2. ..." or "The list is empty."
    """
    # NOTE: list_todos() ignores parameters, is_correct_structure not needed.
    if len(todos) == 0:
        return "The list is empty."
    else:
        tasks = ""
        for i in range(len(todos)):
            tasks += f"\n{i+1}. {todos[i]["task"]} ({todos[i]["priority"]})"
        return tasks

# Assignment spec
def complete_todo(parameters):
    """ AI calls this function to remove a todo item in todos list.
    Args:
        parameters: 1 JSON dictionary entry; expects 1 parameter: "number" (the number of the task in todos list)
    Returns:
        String message; ex. "Completed: buy milk (low)" or err_msg
    """
    err_msg = "Failed to perform action. Reply exactly: {\"type\": \"tool_call_request\", \"tool_name\": \"complete_todo\", \"tool_parameters\": {\"number\": N}}\nWhere N is replaced with the task number from list_todos."
    if is_correct_structure(parameters, ["number"]):
        arg = str(parameters["number"]).strip()
        num = int(arg) if arg.isdecimal() else None
        if num is None:
            return err_msg
        else:
            if 1 <= num <= len(todos):
                task = todos.pop(num - 1)
                return f"Completed: {task["task"]} ({task["priority"]})"
            return "There is no task with that number."
    return err_msg

##### FINANCE_AGENT TOOLS

# Assignment suggestion 
def add_expense(parameters):
    """ AI calls this function to add an expense item in 'expenses' list.
    Args:
        parameters: 1 JSON dictionary entry; expects 2 parameters: "amount", "category"
    Returns:
        String message; if valid amount  > 0, ex. "Recorded 15.00 for pencils" 
                        if valid amount  < 0, ex. "(Refund) -50.00 for Uncategorized Expense"
                        if valid amount == 0, ex. "Amount cannot be zero."
                        else err_msg
    """
    err_msg = "Failed to add in Expenses list. Reply exactly: {\"type\": \"tool_call_request\", \"tool_name\": \"add_expense\", \"tool_parameters\": {\"amount\": N, \"category\": \"...\"}}\nWhere N is a decimal number that excludes currency, and category is the name defined by the user where N was spent on"
    if is_correct_structure(parameters, ["amount", "category"]):
        arg = str(parameters["amount"]).strip()

        try:    # Try these next two operations, if any conversion fails, return error
            amt = Decimal(arg)
            amt = amt.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)     # round amt to 2 decimal places; 12.345 becomes 12.35, 2.5 becomes 2.50
        except InvalidOperation:    # Claude suggested to use InvalidOperation to catch the failure; see AI-NOTES.md
            return err_msg
        
        if not amt.is_finite():     # amt.is_finite() catches NaN
            return err_msg
        
        if amt == 0:        # A zero amount is neither an expense nor a refund. Return error if so.
            return "Amount cannot be zero."

        category = str(parameters["category"]).strip()
        if category == "":  # Catches an empty category, and assigns "Uncategorized Expense"
            category = "Uncategorized Expense"          
        if amt > 0:         # Expense or Refund?
            expenses.append({"amount": amt, "category": category})
            return f"Recorded {amt:.2f} for {category}"
        else:
            expenses.append({"amount": amt, "category": f"Refund: {category}"})
            return f"(Refund) {amt:.2f} for {category}"
    return err_msg

# Inferred
def list_expenses(parameters):
    """ Converts expenses list into a single string sent to call_gpt()
    Returns:
        String of numbered expense items; if amount > 0, ex. "1. 500.00 for shoes" 
                                          if amount < 0, ex. "2. -50.00 for Uncategorized Expenses"
                                          else "You have no recorded expenses." 
    """
    # NOTE: list_expenses() ignores parameters, is_correct_structure not needed.
    if len(expenses) == 0:
        return "You have no recorded expenses."
    else:
        see_expenses = ""
        for i in range(len(expenses)):
            see_expenses += f"\n{i+1}. {expenses[i]["amount"]:.2f} for {expenses[i]["category"]}"
        return see_expenses

# Inferred
def delete_expense(parameters):
    """ AI calls this function to remove an expense item from expenses list.
    Args:
        parameters: 1 JSON dictionary entry; expects 1 parameter: "number" (the number of the expense item in expenses list)
    Returns:
        String message; ex. "Deleted: 200.00 (shoes)" or "There is no expense record with that number." or err_msg
    """
    err_msg = "Failed to delete from Expenses list. Reply exactly: {\"type\": \"tool_call_request\", \"tool_name\": \"delete_expense\", \"tool_parameters\": {\"number\": N}}\nWhere N is replaced with the expense number from list_expenses."
    if is_correct_structure(parameters, ["number"]):
        arg = str(parameters["number"]).strip()
        num = int(arg) if arg.isdecimal() else None
        if num is None:
            return err_msg
        else:
            if 1 <= num <= len(expenses):
                expense = expenses.pop(num - 1)
                return f"Deleted: {expense["amount"]:.2f} ({expense["category"]})"
            return "There is no expense record with that number."
    return err_msg

# Assignment suggestion
def get_total(parameters):
    """ AI calls this function to compute for the total amount of expenses/refunds in expenses list.
        Returns:
            String message; ex. "Expenses Total: 500.00" or "You have no recorded expenses."  
    """
    # NOTE: get_total() ignores parameters, is_correct_structure not needed.
    if len(expenses) == 0:
        return "You have no recorded expenses."
    else:
        total = 0
        for i in range(len(expenses)):
            total += expenses[i]["amount"]
        return f"Expenses Total: {total:.2f}"


### ORGANIZED OPTIONS

# From assignment handout (code)
TODO_TOOLS = {  
    "add_todo": {
        "function": add_todo,
        "description": 'parameters: {"task": "...", "priority": "high" or "low"}. Call it once for each task the user lists.',
    },
    "list_todos": {
        "function": list_todos,
        "description": "parameters: {}",
    },
    "complete_todo": {
        "function": complete_todo,
        "description": 'parameters: {"number": 1}. Use list_todos first to check the task number.',
    },
}

# TODO_AGENT From assignment handout (code); Enhancement: "show_state" parameter used in DEBUG mode
TODO_AGENT = {"name": "To-do list", "personality": TODO_PERSONALITY, "tools": TODO_TOOLS, "show_state": show_todos,}

# Inferred; "Never add numbers yourself" is Claude's text.
FINANCE_TOOLS = {
    "add_expense": {
        "function": add_expense,
        "description": 'parameters: {"amount": N, "category": "..."} where N is a decimal number that excludes currency, and category is the name defined by the user where N was spent on. Amount cannot be zero. Use a negative amount for a refund. Call it once for each expense the user lists.',
    },
    "list_expenses": {
        "function": list_expenses,
        "description": "parameters: {}",
    },
    "delete_expense": {
        "function": delete_expense,
        "description": 'parameters: {"number": 1}. Use list_expenses first to check the expense number.',
    },
    "get_total": {
            "function": get_total,
            "description": 'parameters: {}. Use this for any total or sum. Never add numbers yourself.',
    },
}

# Assignment suggestion + show_state Enhancement
FINANCE_AGENT = {"name": "Finance tracker", "personality": FINANCE_PERSONALITY, "tools": FINANCE_TOOLS, "show_state": show_expenses,}

# AGENTS From assignment handout (code); Assignment suggestion: Added FINANCE_AGENT
AGENTS = {"1": TODO_AGENT, "2": FINANCE_AGENT}

# Enhancement:
def show_menu():
    """ Display agents in AGENTS dictionary as menu options """ 
    print("Which agent do you want to talk to?")
    for key, agent in AGENTS.items():
        print(f"{key}. {agent["name"]}")
    print("[X] Exit")

# Enhancement: Utility for run_agent() in DEBUG mode
def get_state(agent):
    """ Calls the function referenced by the 'show_state' parameter in agent. 
    Args:
        agent: dictionary; ex. TODO_AGENT or FINANCE_AGENT
    Returns:
        String report
    """ 
    if "show_state" in agent:
        return f"State: {agent['show_state']()}"
    return "State: n/a"

# Assignment spec
def run_agent(agent):
    """ This is the main engine that runs the agent selected by the user from main() 
    Args:
        agent: dictionary; ex. TODO_AGENT or FINANCE_AGENT
    """            
    tools = agent["tools"]
    inst = f"{agent["personality"]}\n{FORMAT}\nTools:\n"
    for tool in tools:
        inst += f"{tool}, {tools[tool]["description"]}\n"

    messages = [make_message("system", inst)]
    user = input("You: ")

    while user != "":
        messages.append(make_message("user", user))
        is_working = True
        ai_tool_calls_count = 0     # reset ai_tool_calls_count to 0 before user's prompt is sent to AI.

        while is_working:
            prompt = format_messages(messages)

            if DEBUG:
                print(f"{INDENT}{get_state(agent)}")
                # Optional: uncomment to dump the full message list (large output)
                # print(f"{INDENT}Messages: {debug_mode_messages(messages)}")

            ai = call_gpt(prompt).strip()
            messages.append(make_message("assistant", ai))
            
            try:
                reply = json.loads(ai)
            except Exception as e:
                print("Failed to read response. Please try again.")
                messages.append(make_message("tool", f"Invalid JSON: {e}"))

                if DEBUG:   # if DEBUG is True, display the last message with the error (from "tool")
                    print(f"{INDENT}[result] {messages[-1]['content']}")
                is_working = False                                                  
                break   # exit while is_working loop (jumps straight to getting user's input)

            if not is_correct_structure(reply, ["type"]):
                messages.append(make_message("tool", "Unrecognized response."))

                if DEBUG:
                    print(f"{INDENT}[result] {messages[-1]['content']}")
                ai_tool_calls_count += 1    # An unrecognized response adds to the ai_tool_calls_count

            # Claude's code (one line)
            elif reply["type"] == "response_to_human" and is_correct_structure(reply, ["message"]):
                print("Agent:", reply["message"])
                is_working = False

            # Claude's code (the isinstance(...) clause); the rest of this elif line is mine
            elif reply["type"] == "tool_call_request" and is_correct_structure(reply, ["tool_name", "tool_parameters"]) and isinstance(reply["tool_name"], str):
                tool_name = reply["tool_name"]
                tool_parameters = reply["tool_parameters"]   

                ai_tool_calls_count += 1
                print(f"{INDENT}[tool call] {tool_name} {tool_parameters}")

                if tool_name in tools:      # From assignment handout (snippet): "tools[tool_name]["function"](tool_parameters)"                           
                    messages.append(make_message("tool", tools[tool_name]["function"](tool_parameters)))
                else: 
                    messages.append(make_message("tool", f"Unknown tool: {tool_name}"))
                                    
                if DEBUG:
                    print(f"{INDENT}[result] {messages[-1]['content']}")

            else:   # For any other wrong reply...
                messages.append(make_message("tool", "Invalid reply."))
                ai_tool_calls_count += 1
                # is_working = False
                if DEBUG:
                    print(f"{INDENT}[result] {messages[-1]['content']}")

            if ai_tool_calls_count >= MAX_TOOL_CALLS:
                print(f"{INDENT}Too many tool calls, so I stopped.")
                is_working = False

        user = input("You: ")


def main():
    print("\n\nAGENT DEMO by Monica Mae C. Ragaza for CiPX 2026\n")
    show_menu()

    using = True
    while using:
        choice = input("> ").strip().lower()
        if choice in AGENTS:
            run_agent(AGENTS[choice])
            show_menu()     # When user is done, present menu again
        elif choice == "x": # User can exit with "X"
            using = False
        else:   # Any other input, print instruction for correct input.
            print("Pick a number from the menu, or X to exit.")


    print("\n\nThanks for using AGENT DEMO by Monica Mae C. Ragaza!\n\n")

if __name__ == "__main__":
    main()






