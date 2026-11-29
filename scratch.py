# Copyright © 2026 Monica Mae C. Ragaza for original documentation and code in this file.
# All rights reserved. Shared for coursework review only. To request permission, open an
# issue on this repository.
#
# Starting point: Stanford Code in Place X (CiPX) "Build an Agent" assignment. Text and 
# structure supplied by the assignment remain Stanford's and are marked "From assignment 
# handout" where copied.
# 
# AI assistance (Claude): guidance, review and teaching examples.
# 
# Attributions: Python features Claude named in guidance (including the InvalidOperation 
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

def run_agent(agent):
    # call one agent (ex. TODO_AGENT); give its options
    tools = agent["tools"]
    inst = f"{agent["personality"]}\n{FORMAT}\nTools:\n"
    for tool in tools:
        inst += f"{tool}, {tools[tool]["description"]}\n"


def load_expenses():
    add_expense({"amount": "12.50", "category": "lunch"})
    add_expense({"amount": 12.5, "category": "  "})
    add_expense({"amount": 7, "category": "bus"})
    add_expense({"amount": "-5", "category": "lunch"})

def show_expenses():            
    # Directly converts expenses list to string. 
    # If FINANCE_AGENT is active, "show_state" references show_expenses() 
    # return str(expenses)
    return "\n".join(str(e) for e in expenses) 

def test_show_expense():
    load_expenses()
    print('Test: show_expenses() *Join version')
    print(show_expenses())
    print(expenses, end = "    ")
    print(expenses[1]["amount"], expenses[2]["amount"], expenses[3]["amount"], end = " ")
    print(expenses[1]["amount"] + expenses[2]["amount"] + expenses[3]["amount"])


def main(): 
    
    print('Test 1: ("1", ["number"])', end = "    ")
    test_1_result = is_correct_structure("1", ["number"])
    print(f"Result: {test_1_result}\n")

    print('Test 2: (None, ["number"])', end = "    ")
    test_2_result = is_correct_structure(None, ["number"])
    print(f"Result: {test_2_result}\n")

    print('Test 3: ([], ["number"])', end = "    ")
    test_3_result = is_correct_structure([], ["number"])
    print(f"Result: {test_3_result}\n")

    print('Test 4: ({}, ["number"])', end = "    ")
    test_4_result = is_correct_structure({}, ["number"])
    print(f"Result: {test_4_result}\n")

    print('Test 5: ({"x": 1}, ["number"])', end = "    ")
    test_5_result = is_correct_structure({"x": 1}, ["number"])
    print(f"Result: {test_5_result}\n")

    print('Test 6: ({"number": 1}, ["number"])', end = "    ")
    test_6_result = is_correct_structure({"number": 1}, ["number"])
    print(f"Result: {test_6_result}\n")

    print('Test 7: ({"number": "1"}, ["number"])', end = "    ")
    test_7_result = is_correct_structure({"number": "1"}, ["number"])
    print(f"Result: {test_7_result}\n")

    print('Test 8: ({}, [])', end = "    ")
    test_8_result = is_correct_structure({}, [])
    print(f"Result: {test_8_result}\n")

    print('Test 9: ("my number", ["number"])', end = "    ")
    test_9_result = is_correct_structure("my number", ["number"])
    print(f"Result: {test_9_result}\n")

    print('Test 10: complete_todo("1")', end = "    ")
    test_10_result = complete_todo("1")
    print(f"Result: {test_10_result}\n")

    print('Test 11: complete_todo({})', end = "    ")
    test_11_result = complete_todo({})
    print(f"Result: {test_11_result}\n")

    print('Test 12: complete_todo({"number": "abc"})', end = "    ")
    test_12_result = complete_todo({"number": "abc"})
    print(f"Result: {test_12_result}\n")

    print('Test 13: complete_todo({"number": 0})', end = "    ")
    test_13_result = complete_todo({"number": 0})
    print(f"Result: {test_13_result}\n")

    print('Test 14: complete_todo({"number": " 2 "})', end = "    ")
    test_14_result = complete_todo({"number": " 2 "})
    print(f"Result: {test_14_result}\n")

    print('Test 15: add_todo("buy milk")', end = "    ")
    test_15_result = add_todo("buy milk")
    print(f"Result: {test_15_result}\n")
    print(todos)
    todos.clear()

    print('Test 16: add_todo({})', end = "    ")
    test_16_result = add_todo({})
    print(f"Result: {test_16_result}\n")
    print(todos)
    todos.clear()

    print('Test 17: add_todo({"task": "x"})', end = "    ")
    test_17_result = add_todo({"task": "x"})
    print(f"Result: {test_17_result}\n")
    print(todos)
    todos.clear()

    print('Test 18: add_todo({"priority": "high"})', end = "    ")
    test_18_result = add_todo({"priority": "high"})
    print(f"Result: {test_18_result}\n")
    print(todos)
    todos.clear()

    print('Test 19: add_todo({"task": "x", "priority": "high"})', end = "    ")
    test_19_result = add_todo({"task": "x", "priority": "high"})
    print(f"Result: {test_19_result}\n")
    print(todos)
    todos.clear()

    print('Test 20: print(TODO_AGENT["show_state"]())', end = "    ")
    todos.extend([{"task": "a", "priority": "high"}, {"task": "b", "priority": "low"}])
    # run_agent(TODO_AGENT) # not needed
    print(TODO_AGENT["show_state"])
    print(TODO_AGENT["show_state"]())
    todos.clear()

    print()
    print('Test 21: get_state(TODO_AGENT)', end = "    ")
    todos.extend([{"task": "a", "priority": "high"}, {"task": "b", "priority": "low"}])
    print(get_state(TODO_AGENT))
    print()
    todos.clear()

    print('Test 22: get_state({})', end = "    ")
    todos.extend([{"task": "a", "priority": "high"}, {"task": "b", "priority": "low"}])
    print(get_state({}))
    print()
    todos.clear()

    print(f"\nadd_expense valid inputs:")

    print('Test 23: add_expense({"amount": "12.50", "category": "lunch"})', end = "    ")
    test_23_result = add_expense({"amount": "12.50", "category": "lunch"})
    print(f"Result: {test_23_result}\n")
    print(expenses)
    expenses.clear()

    print('Test 24: add_expense({"amount": 12.5, "category": " "})', end = "    ")
    test_24_result = add_expense({"amount": 12.5, "category": " "})
    print(f"Result: {test_24_result}\n")
    print(expenses)
    expenses.clear()

    print('Test 25: add_expense({"amount": 7, "category": "bus"})', end = "    ")
    test_25_result = add_expense({"amount": 7, "category": "bus"})
    print(f"Result: {test_25_result}\n")
    print(expenses)
    expenses.clear()

    print('Test 26: add_expense({"amount": "-5", "category": "lunch"})', end = "    ")
    test_26_result = add_expense({"amount": "-5", "category": "lunch"})
    print(f"Result: {test_26_result}\n")
    print(expenses)
    expenses.clear()

    print('Test 27: add_expense({"amount": "12.345", "category": "x"})', end = "    ")
    test_27_result = add_expense({"amount": "12.345", "category": "x"})
    print(f"Result: {test_27_result}\n")
    print(expenses)
    expenses.clear()

    print('Test 28: add_expense({"amount": " 3 ", "category": " lunch "})', end = "    ")
    test_28_result = add_expense({"amount": " 3 ", "category": " lunch "})
    print(f"Result: {test_28_result}\n")
    print(expenses)
    expenses.clear()

    print('Test 29: add_expense({"amount": "1e2", "category": "x"})', end = "    ")
    test_29_result = add_expense({"amount": "1e2", "category": "x"})	
    print(f"Result: {test_29_result}\n")
    print(expenses)
    expenses.clear()
    
    print(f"\nadd_expense invalid inputs:")

    print('Test 30: add_expense({"amount": "abc", "category": "x"})', end = "    ")
    test_30_result = add_expense({"amount": "abc", "category": "x"})
    print(f"Result: {test_30_result}\n")
    print(expenses)
    expenses.clear()

    print('Test 31: add_expense({"amount": "", "category": "x"})', end = "    ")
    test_31_result = add_expense({"amount": "", "category": "x"})
    print(f"Result: {test_31_result}\n")
    print(expenses)
    expenses.clear()

    print('Test 32: add_expense({"amount": "NaN", "category": "x"})', end = "    ")
    test_32_result = add_expense({"amount": "NaN", "category": "x"})
    print(f"Result: {test_32_result}\n")
    print(expenses)
    expenses.clear()

    print('Test 33: add_expense({"amount": "Infinity", "category": "x"})', end = "    ")
    test_33_result = add_expense({"amount": "Infinity", "category": "x"})
    print(f"Result: {test_33_result}\n")
    print(expenses)
    expenses.clear()

    print('Test 34: add_expense({"amount": "1e30", "category": "x"})', end = "    ")
    test_34_result = add_expense({"amount": "1e30", "category": "x"})
    print(f"Result: {test_34_result}\n")
    print(expenses)
    expenses.clear()

    print('Test 35: add_expense({"amount": True, "category": "x"})', end = "    ")
    test_35_result = add_expense({"amount": True, "category": "x"})
    print(f"Result: {test_35_result}\n")
    print(expenses)
    expenses.clear()

    print('Test 36: add_expense({"amount": "0", "category": "x"})', end = "    ")
    test_36_result = add_expense({"amount": "0", "category": "x"})
    print(f"Result: {test_36_result}\n")
    print(expenses)
    expenses.clear()

    print('Test 37: add_expense({"amount": "0.001", "category": "x"})', end = "    ")
    test_37_result = add_expense({"amount": "0.001", "category": "x"})
    print(f"Result: {test_37_result}\n")
    print(expenses)
    expenses.clear()

    print('Test 38: add_expense({"amount": "-0.001", "category": "x"})', end = "    ")
    test_38_result = add_expense({"amount": "-0.001", "category": "x"})
    print(f"Result: {test_38_result}\n")
    print(expenses)
    expenses.clear()

    print('Test 39: add_expense({"amount": "12.50"})', end = "    ")
    test_39_result = add_expense({"amount": "12.50"})
    print(f"Result: {test_39_result}\n")
    print(expenses)
    expenses.clear()

    print('Test 40: add_expense("12.50")', end = "    ")
    test_40_result = add_expense("12.50")
    print(f"Result: {test_40_result}\n")
    print(expenses)
    expenses.clear()
    
    print(f"\nlist_expenses:")

    print('Test 41: list_expenses({}) on an empty list', end = "    ")
    test_41_result = list_expenses({})
    print(f"Result: {test_41_result}\n")
    print(expenses)
    expenses.clear()

    load_expenses()

    print('Test 42: list_expenses({}) after setup', end = "    ")
    test_42_result = list_expenses({})
    print(f"Result: {test_42_result}\n")
    print(expenses)
    expenses.clear()

    print(f"\nget_total:")

    print('Test 43: get_total({}) on an empty list', end = "    ")
    test_43_result = get_total({})
    print(f"Result: {test_43_result}\n")
    print(expenses)
    expenses.clear()

    load_expenses()

    print('Test 44: get_total({}) after setup', end = "    ")
    test_44_result = get_total({})
    print(f"Result: {test_44_result}\n")
    print(expenses)
    expenses.clear()

    load_expenses()

    print('Test 45: get_total({}) after setup plus add_expense({"amount": "12.345", "category": "x"})', end = "    ")
    add_expense({"amount": "12.345", "category": "x"})
    test_45_result = get_total({})
    print(f"Result: {test_45_result}\n")
    print(expenses)
    expenses.clear()    

    print('Test 46: get_total({}) after only add_expense({"amount": "0.10", ...}) and add_expense({"amount": "0.20", ...})', end = "    ")
    add_expense({"amount": "0.10", "category": "x"})
    add_expense({"amount": "0.20", "category": "x"})
    test_46_result = get_total({})
    print(f"Result: {test_46_result}\n")
    print(expenses)
    expenses.clear()  

    print('Test 47: get_total({}) after only add_expense({"amount": "-5", "category": "lunch"})', end = "    ")
    add_expense({"amount": "-5", "category": "lunch"})
    test_47_result = get_total({})
    print(f"Result: {test_47_result}\n")
    print(expenses)
    expenses.clear()  
    
    print(f"\ndelete_expense:")

    load_expenses()

    print('Test 48: delete_expense({"number": 1})', end = "    ")
    test_48_result = delete_expense({"number": 1})
    print(f"Result: {test_48_result}\n")
    print(expenses)

    print('Test 49: get_total({}) right after the delete above', end = "    ")
    test_49_result = get_total({})
    print(f"Result: {test_49_result}\n")
    print(expenses)
    expenses.clear()
    
    load_expenses()

    print('Test 50: delete_expense({"number": "2"})', end = "    ")
    test_50_result = delete_expense({"number": "2"})
    print(f"Result: {test_50_result}\n")
    print(expenses)
    expenses.clear()

    load_expenses()

    print('Test 51: delete_expense({"number": 4})', end = "    ")
    test_51_result = delete_expense({"number": 4})
    print(f"Result: {test_51_result}\n")
    print(expenses)
    expenses.clear()

    load_expenses()  

    print('Test 52: delete_expense({"number": 5})', end = "    ")
    test_52_result = delete_expense({"number": 5})
    print(f"Result: {test_52_result}\n")
    print(expenses)
    expenses.clear()

    load_expenses()  

    print('Test 53: delete_expense({"number": 0})', end = "    ")
    test_53_result = delete_expense({"number": 0})
    print(f"Result: {test_53_result}\n")
    print(expenses) 
    expenses.clear()

    print('Test 54: delete_expense({"number": 1}) on an empty list', end = "    ")
    test_54_result = delete_expense({"number": 1})
    print(f"Result: {test_54_result}\n")
    print(expenses)
    expenses.clear()

    load_expenses()

    print('Test 55: delete_expense({"number": -1})', end = "    ")
    test_55_result = delete_expense({"number": -1})
    print(f"Result: {test_55_result}\n")
    print(expenses)
    expenses.clear()

    load_expenses()

    print('Test 56: delete_expense({"number": "abc"})', end = "    ")
    test_56_result = delete_expense({"number": "abc"})
    print(f"Result: {test_56_result}\n")
    print(expenses)
    expenses.clear()

    load_expenses()

    print('Test 57: delete_expense({"number": 1.5})', end = "    ")
    test_57_result = delete_expense({"number": 1.5})
    print(f"Result: {test_57_result}\n")
    print(expenses)
    expenses.clear()

    load_expenses()

    print('Test 58: delete_expense({"number": True})', end = "    ")
    test_58_result = delete_expense({"number": True})
    print(f"Result: {test_58_result}\n")
    print(expenses)
    expenses.clear()

    load_expenses()

    print('Test 59: delete_expense({})', end = "    ")
    test_59_result = delete_expense({})
    print(f"Result: {test_59_result}\n")
    print(expenses)
    expenses.clear()
    

if __name__ == "__main__":
    main()