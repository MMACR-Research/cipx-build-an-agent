Copyright © 2026 Monica Mae C. Ragaza for original documentation in this file. All rights reserved. Shared for coursework review only. AI assistance (Claude), ongoing: review, evidence checks, and help drafting Best Practices entries; (Gemini): general research, quotes. To request permission, open an issue on this repository. Full notice in the [Copyright](#copyright) section (bottom).


# Build an Agent Demo (CiPX Week 6 extra)

## What it is
"Build an Agent" is a Week 6 extra assignment (Beyond CiPX) that continues from the Week 6 Chatbot assignment. I downloaded the starter code, set up a local environment, and worked through the 8 milestones. This repo has my Agent Demo, which currently has two agents: To-do list and Finance tracker.

The To-do list agent follows the assignment. The assignment suggested a finance tracker as an example, and I designed mine myself. I added enhancements to both for error handling and tidier structure, and the Finance tracker records negative amounts as refunds. My aim was not only to deliver what was asked but to learn how to build it properly.

Original assignment instructions: https://codeinplace.stanford.edu/cipx/build-an-agent

I'm now building a third agent of my own, a file-reader demo, which is not in this repo yet.

Claude is working alongside me as I build these agents. Claude reviews my work, gives feedback, and explains concepts, while I decide the direction and write the code. The parts that came from Claude are marked in the code and listed in AI-NOTES.md.

I plan to use what I learn here in my final project for PAI, Stanford's Probability for AI course. That is why, beyond completing the assignment, I logged outcomes that can serve as baselines and help me form hypotheses.

A reference to this Agent Demo will also appear in my CiPX final project, a menu that brings together my favorite enhanced assignments, including my own versions of "Guess my Animal", "Wordle", "Emoji Translator" and the "Chatbot". The link to this repo is still pending. The [final project](https://codeinplace.stanford.edu/cipx/share/rC8VIBW5vuuHDSmbl9FX) is hosted in CiPX: https://codeinplace.stanford.edu/cipx/share/rC8VIBW5vuuHDSmbl9FX

## Setup and run
You need Python 3.12 or newer and a course API key (from the course's build-an-agent/key page; it works only for course students).

1. Put the course's `notopenai/` folder next to `main.py`.
2. Copy `ai_example.py` to `ai.py` and replace the placeholder with your key. `ai.py` is deliberately not in this repo, so never commit or share it.
3. Run `python main.py` (Windows) or `python3 main.py` (Mac).

## Prompt versions
### Prompt baseline v2 (23 Nov 2026)
- Definition: `FORMAT_VERSIONS` v2 + `TODO_PERSONALITY_VERSIONS` v1 + `FINANCE_PERSONALITY_VERSIONS` v1, selected by `FV_ACTIVE` / `TPV_ACTIVE` / `FPV_ACTIVE` in `ABT_INST.py`.
- Tool descriptions are still in main.py (including the get_total sentence). This build (baseline v2) includes them.
- Verified by: prompt text imported from ABT_INST.py compared against the pre-split text, no model calls: pass
- Git tag: baseline-v2 (set at the first commit).
- Runs before this baseline used earlier code and are not pooled with later runs.
- My intent with this approach is to simplify A/B testing for PAI later.

#### ABT_INST.py baseline hashes
```
FORMAT                  833fa04f4b6f
TODO_PERSONALITY        c87e61832c98
FINANCE_PERSONALITY     4148cdf5cc9d
```
To recompute them, run this from the repo folder (no model calls, no key needed):
```
python -c "import hashlib, ABT_INST as a; [print(n, hashlib.sha256(getattr(a, n).encode('utf-8')).hexdigest()[:12]) for n in ('FORMAT','TODO_PERSONALITY','FINANCE_PERSONALITY')]"
```
On a Mac, use `python3`.

## Files
Needed to run it (not in this repo):
```
notopenai/      from the course's starter code zip
ai.py           you create it from ai_example.py (see Setup)
```
The starter code's own README.txt also comes with the course's zip.

This repo has:
```
.gitignore
ABT_INST.py         prompt text versions and selectors
ai_example.py
AI-NOTES.md         A running list of what AI did and what I did
BEST-PRACTICES.md
main.py
README.md           this file
scratch.py          checks that make no model calls
```

## Comment documentation conventions
This project uses compact Google-style docstrings for consistency in Python files. 
The convention is meant for human readers, some sections are project-specific and appear as plain text.

### Example function comment in Python
```
    """ Converts a structured list of message dictionaries into a single string 
        sent to call_gpt()
    Args:
        messages: list of dictionaries; 1 message = 1 dictionary in 'messages' list
    Returns:
        Single (long) string of converted messages; all messages are returned in each AI call.
    Insight:
        [Proposed, unverified] BP-C01 suggests sending the `messages` list as-is.
        This function is kept as the assignment specifies, for learning purposes.
        See BEST-PRACTICES.md.
    """
```

## Best practices (proposed guidelines)
Best practices are grouped as Coding (BP-C), from writing code for this project and other CiPX assignments, and PAI (BP-P), for other learnings useful to Probability for AI.

**Every entry is a proposed guideline, not an established rule.** Each one is something I observed and wrote down so I can test it later. Entries stay marked *Proposed* until evidence is recorded in [BEST-PRACTICES.md](BEST-PRACTICES.md), and they may change or be dropped.

#### Preview draft
* BP-C01 *(Proposed, unverified)*: Send the `messages` list as-is.

More to be added. I'm curious how they hold up.


## AI use
AI use is described in AI-NOTES.md and follows the course's AI policy: https://codeinplace.stanford.edu/cipx/ai-policy

## Copyright
Copyright © 2026 Monica Mae C. Ragaza for original documentation and code in this repository. All rights reserved. Shared for coursework review only. To request permission, open an issue on this repository.

Starting point: Stanford Code in Place X (CiPX) "Build an Agent" assignment. Text and structure supplied by the assignment remain Stanford's and are marked "From assignment handout" where copied.

Course AI policy: https://codeinplace.stanford.edu/cipx/ai-policy

Attributions: Noted in each file. AI assistance (Claude) is otherwise used for guidance, review, and teaching examples in unrelated domains. None of those examples are in this repository.

Code marked "Enhancement", "Assignment spec", "Assignment suggestion" and "Inferred" are the author's. Code without a marker, and documentation in comments and docstrings, is the author's.