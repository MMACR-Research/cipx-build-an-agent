# Copyright © 2026 Monica Mae C. Ragaza for original documentation and code in this file.
# All rights reserved. Shared for coursework review only. To request permission, open an
# issue on this repository.
#
# Starting point: Stanford Code in Place X (CiPX) "Build an Agent" assignment. Text and 
# structure supplied by the assignment remain Stanford's and are marked "From assignment 
# handout" where copied.
# 
# Code marked "Enhancement", "Assignment spec", "Assignment suggestion" and "Inferred" are the 
# author's. Code without a marker, and documentation in comments and docstrings, is the author's.


# From assignment handout (code)
from notopenai import NotOpenAI

# From assignment handout (text, code)
# Paste your Code in Place key between the quotes.
# Treat it like a password: don't share this file.
API_KEY = "noai-..."

### Completed Milestone 1: Create the client and write call_gpt below.

# From assignment handout (code)
client = NotOpenAI(api_key=API_KEY) 

# From assignment handout (snippets: create call, output_text)
def call_gpt(prompt):
    return client.responses.create(model="gpt-5-nano", input=prompt).output_text

