Copyright © 2026 Monica Mae C. Ragaza for original documentation in this file. All rights reserved. Shared for coursework review only. AI assistance (Claude): guidance, review and reconstructing notes from earlier chats.


# AI notes
For each Milestone, Claude reviewed and pointed; I wrote the program code, apart from the parts that came from Claude and listed here. AI notes reconstructed with the help of Claude.

See Course AI policy: https://codeinplace.stanford.edu/cipx/ai-policy

## Milestone 1: call_gpt
- **Claude did:** instructed me how to set up Python, then VS Code, securely to protect the API key.
- **I did:** set up the local environment, set the key, wrote call_gpt, moved the Week 6 chatbot into main.py, and tested it after porting.

## Milestone 2: ADD
- **Claude did:** reviewed the initial add_todo; it worked as expected.
- **I did:** designed the logic and wrote the code. The AI calls "ADD:" and the program adds what follows to todos.

## Milestone 3: LIST
- **Claude did:** reviewed list_todos and format_messages (both worked). Suggested fake replies to test the while loop and MAX_TOOL_CALLS. Spotted GPT repeating ADD for added tasks (a known limitation, left for M5).
- **I did and decided:** designed and wrote the single while is_working: loop, the MAX_TOOL_CALLS check, the .strip() and first-line guard, and the LIST output. Decided not to dedupe in code.

## Milestone 4: DONE
- **Claude did:** spotted a confusing instruction that needed rewording now that "DONE" is a command. Reviewed the initial complete_todo. Covered any() and tuple startswith, tuples vs lists, ALL_CAPS as convention, and isdecimal().
- **I did and decided:** reworded the instruction. Designed and wrote the COMMANDS guard, the DONE branch, and complete_todo (range check before pop(number - 1)). Removed the debug pause. Logged repeats and misreports without deduping.

## Milestone 5: JSON format
- **Claude did:** clarified the assignment's JSON TOOL_CALLS instructions. Suggested repr() for debugging.
- **I did and decided:** converted TOOL_CALLS, saved the raw reply before json.loads, and branched on reply["type"]. Beyond the assignment, wrote debug_mode_messages and error handling for invalid parameters, commands and types. Verified MAX_TOOL_CALLS with 1, then set it back to 5. Parked stale numbers, "Task added" with no tool call, and LIST answered from history.

## Milestone 6: priority
- **Claude did:** explained todos storing dicts vs tools returning status strings, and why a wrong argument count raises TypeError. Pointed out task[num] lookups, a missing parenthesis, and isdecimal() on the whole dict. Reviewed the retry message. Analyzed the transcript and suggested a failure tally with 1/sqrt(n) ranges. Snippets: greet() and single-quote examples.
- **I did and decided:** rewrote add_todo for priority, updated TOOL_CALLS, and wrote the tool, dispatch and retry-message code. Used repr() and a pause input (commented out after testing). Chose int() inside complete_todo with the check in main(). Designed the test probes. Parked the stale-number and duplicate fixes. Kept failure observations for PAI.

## Milestone 7: unknown tools
- **Claude did:** explained isinstance, dict vs string, and ignored arguments. Flagged crash risks and the format-line conflict. Suggested debug print examples. Analyzed three transcripts.
- **I did and decided:** wrote add_todo validation (fixing the any() line), the unknown-tool change, the INDENT removal and the DEBUG switch. Removed the false delete_todo line. Ran the MAX_TOOL_CALLS limit test and the "what should I do first?" / "abc" / "123" test. That test showed three unrequested writes: a task added on an empty list, a duplicate add, and a completion. Later milestones resolved these, and a retest on the final build made no write. Kept the priority limits in the prompt and the transcripts for PAI.

## Milestone 8a: refactor
- **Claude did:** explained the agent-dictionary idea (dog/cat, shout, has_key), constant ordering, the FORMAT/TOOL_CALLS split, and the agent["show_state"]() pattern (pets example). Reviewed complete_todo, add_todo, run_agent, Move B and the helper. Found the in test running before the dict check on None, a type test rejecting numbers, a missing not, and the "show_todos"/"show_state" mismatch. Explained break vs is_working. Recommended the key design over name-matching. Snippets: exception-type check, todos.clear() setup for scratch.py, a DEBUG print, an example elif.
- **I did and decided:** split into 8a and 8b. Wrote TODO_PERSONALITY, TODO_TOOLS, TODO_AGENT, the FORMAT merge, the run_agent prompt builder, Move A, Move B, the Unrecognized-type counting, and is_correct_structure (my design). Set up scratch.py for brute-force tests. Wrote the try/except and type guard, and kept list_todos out of the helper. Added show_state as my own debugging feature (show_todos, the key, get_state, a placeholder). Ran scratch tests 21 and 22, the forced type test, the standard test and a DEBUG-off chat. Parked prompt A/B tests until after the final.
- **Claude's self-corrections:** the FORMAT/TOOL_CALLS explanation was unclear and corrected twice. One item was re-listed after it was done. The try/except and the guard have to land together.
- **Claude's code (one line):** Claude suggested one line of code specific to this project, as an example of a validation pattern using parameter names from my code: elif reply["type"] == "response_to_human" and is_correct_structure(reply, ["message"]):. I kept it. It is marked with a comment in the code and is the only project-specific line in this repository written by Claude.

## Milestone 8b: finance agent, menu
- **Claude did:** reviewed each finance function draft and flagged a set instead of a dict, a shadowed expenses, wrong delete_expense keys, a tool-name typo, isdecimal() on money, a format spec in a dict literal, zero treated as a refund, quantize outside the try, a category fix on the wrong variable, and the zero sentence inside err_msg. Wrote the scratch-test table. Traced the demo bug: finance adds failed over the category name in the tool description. Explained the duplicate State: prints. Reviewed the FORMAT edit and ABT_INST.py. Snippets: pets example, try/except InvalidOperation, category one-liner, zero-check return, menu outline, load_setup sketch, DEBUG print split, equality-check prints, RUN_LABEL, import line.
- **I did and decided:** chose the decimal library and Decimal for money amounts instead of isdecimal(); Claude agreed. Wrote FINANCE_PERSONALITY, FINANCE_TOOLS, FINANCE_AGENT add_expense, list_expenses, delete_expense, get_total, show_expenses, show_menu and main. Decided half-up rounding, zero rejected, negatives as refunds, blank category as Uncategorized Expense. Wrote the description and err_msg fixes. Ran scratch tests 23 to 59 and the real-model demos. Designed ABT_INST.py. Decided to submit it with main.py (purpose stated) and keep scratch.py. Parked A/B tests for PAI, decided to backfill notes and keep my own run dataset, and chose option B (Build an Agent extended beyond the assignment).
- **Claude suggested (standard-library idioms, not project logic):** (after using DECIMAL) the InvalidOperation import and except InvalidOperation: clause around Decimal rounding in add_expense, and is_finite() method (main.py, copied in scratch.py). I typed as suggested; the code around them is mine. The other Claude snippets were examples in unrelated domains that I studied and did not use.
- **Claude's self-corrections:** the 12.5 + 7.3 float example was wrong. Claude claimed is_finite() was redundant, but NaN doesn't raise in quantize. The delete-chain table in scratch.py assumed fresh lists. Claude said ABT_INST.py could stay out of the submission until main.py imported it, but I went with using it for continuing A/B testing.

## After 8b: Git, README, license
- **Claude did:** explained how to find leftover debug lines. Supplied one SHA-256 fingerprint command (FORMAT, TODO_PERSONALITY, FINANCE_PERSONALITY), .gitignore entries, the key search and git grep --cached, the Git sequence (init, identity, add, commit, tag, remote, push), agent3 branch commands and Git Bash versions. Read my git ls-files and git grep output. Explained license options, checking PolyForm by web search. Drafted the v2 baseline note wording. Reviewed my README and Agent 3 flow. Wrote template prompts.
- **Gemini did:** Google AI Mode (Gemini) supplied the quote used in BP-C01 (26 Nov 2026), plus general research. The quote is marked "Unverified Claim" in BEST-PRACTICES.md.
- **I did and decided:** removed stale commented prints. Ran the fingerprint command and recorded the three values. Renamed README.txt to STARTER_KIT_README.txt and wrote README.md. Later decision: STARTER_KIT_README.txt is not published in this repo, to avoid republishing Stanford's text. It is listed in .gitignore. Picked type of licensing for code and verified paper. Baseline first, Agent 3 later on a branch. Designed the Agent 3 flow. Decided to add a one-file demo agent (not a coding agent) after AI-NOTES, Best Practices and the push. Staged the eight-file baseline; the key and placeholder checks came back empty. Kept the Gemini quote as unverified and left BP-C01's Evidence as Pending until I test it.
- _Note:_ Baseline hashes are recorded in the README with the command to recompute them.

## Consolidation of Best Practices
- **Claude did:** summarized my Python learnings from L03 into a BP candidate list with short explanations (a draft for README display; I'm vetting each item myself). A separate PAI candidate list exists and is not covered by this push. Gave a brief review of my BP-C01 draft and suggested how to present and label it (status wording and a draft notice).
- **Not yet done:** checking BP-C01's claim against evidence; converting candidates into BP entries.
- **I did and decided:** BP-C01 is my own observation, from my Week 1 and Week 6 experiences (not in Claude's candidate list). I drafted the entry myself, demonstrated using `format_messages()` how it would be referenced from main.py within comments. The "proposed guidelines" framing is mine. I designed the BP entry snapshot format (premise, where it stands, questions to explore for PAI). The candidates stay candidates until I convert them to BP-C/BP-P entries from my own experience and evidence. Kept the Gemini quote marked as unverified and left Evidence as Pending.


## Python features Claude named:
| Feature  | Kind | Where Used | Classification |
|----------|------|------------|----------------|
| InvalidOperation  | standard library (decimal exception class) | add_expense in main.py; its copy in scratch.py | guidance |
| is_finite() | standard library (Decimal method) | same two places | guidance |
| isinstance | built-in function | is_correct_structure()<br>elif line in run_agent() | guidance<br>Claude's code (marked) |
| .clear() | list method | scratch.py | guidance |

## Claude's text (instruction wording):
| Sentence  | Where Used | Observed Effect | Classification |
|----------|------|------------|----------------|
| Never add numbers yourself | FINANCE_TOOLS["get_total"] | 27 Nov Finance run, after the magic-cards refund the agent stated "New total: 248.95" without calling get_total. | Claude's text, typed by me |




---

Copyright © 2026 Monica Mae C. Ragaza for original documentation in this file. All rights reserved. Shared for coursework review only.

Starting point: Stanford Code in Place X (CiPX) "Build an Agent" assignment. Text and structure supplied by the assignment remain Stanford's.

Course AI policy: https://codeinplace.stanford.edu/cipx/ai-policy

AI assistance (Claude): guidance, review and reconstructing notes from earlier chats. 