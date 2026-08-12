# Homework Hint Coach

**An AI tutor that teaches students to think through problems — not just hand them the answer.**

Homework Hint Coach is a Streamlit application that helps students work through math and STEM homework using progressive, adaptive hints instead of complete solutions. It runs entirely offline on a local LLM via Ollama, so there's no API cost and no student data ever leaves the machine.

<table>
<tr>
<td width="33%"><img src="docs/homework-hint-coach.png" alt="Student enters a homework question"/><br/><sub><b>1. Ask your question</b></sub></td>
<td width="33%"><img src="docs/homework-hint-coach2.png" alt="Coach gives a guided hint"/><br/><sub><b>2. Get a guided hint</b></sub></td>
<td width="33%"><img src="docs/homework-hint-coach3.png" alt="Coach evaluates the student's attempt"/><br/><sub><b>3. Get feedback on your attempt</b></sub></td>
</tr>
</table>

---

## The Problem

Students increasingly turn to AI chatbots for homework help — but most AI tools just hand over a complete, copyable answer. That solves the assignment and skips the learning.

## What It Does

Homework Hint Coach behaves like a patient tutor sitting next to the student, not an answer engine:

1. The student shares their homework question.
2. The coach gives one small, focused hint — never the full method.
3. The student attempts the next step themselves.
4. The coach evaluates their reasoning and responds with specific feedback.
5. Hint strength adjusts dynamically: a light nudge when the student is close, a more direct hint when they're stuck.
6. A full worked solution is only offered — using a *similar* example, never their exact problem — after several genuine attempts.

## Technical Highlights

- **Fully local inference** — powered by `llama3.2:3b` through Ollama. No external API calls, no usage costs, works offline.
- **Behavior encoded through prompt design, not hardcoded logic** — the tutoring rules (hint escalation, refusal to give full answers, evaluating student reasoning) live in a carefully engineered system prompt rather than brittle if/else branching.
- **Custom design system, built from scratch** — a restrained light theme (forest green accent, Manrope typeface) implemented with custom CSS inside Streamlit, deliberately avoiding generic icon/emoji-driven AI-app UI patterns.
- **Stateful multi-turn tutoring session** — conversation history is preserved and fed back to the model each turn so it can track what hints were already given and how the student is progressing.

## Tech Stack

| Layer | Tool |
|---|---|
| UI | Streamlit + custom CSS |
| LLM runtime | Ollama (local) |
| Model | llama3.2:3b |
| Language | Python |

## Getting Started

**Prerequisites:** Ollama installed and running locally.

```bash
# Clone the repo
git clone https://github.com/itsunaiza301-del/AI-Homework-coach.git
cd AI-Homework-coach

# Set up the environment
python -m venv venv
venv\Scripts\activate        # on Windows
# source venv/bin/activate   # on macOS/Linux

pip install -r requirements.txt

# Pull the model (first time only)
ollama pull llama3.2:3b

# Run the app
streamlit run app.py
```

The app opens automatically at `http://localhost:8501`.

## Project Structure

```
├── app.py                   # Streamlit UI, session state, and hint-loop flow
├── coach_engine.py          # Ollama integration + tutoring system prompt
├── requirements.txt         # Python dependencies
├── .streamlit/config.toml   # Light theme configuration
└── project_spec.md          # Original product spec this was built against
```

## Design Philosophy

The interface intentionally avoids the cluttered, icon-heavy look common in AI chat tools. Student and coach turns are distinguished purely through label, alignment, and a single accent color rather than avatars or emoji — the goal was a calm, focused reading experience that feels more like margin notes from a tutor than a chatbot.


## License

See [LICENSE](./LICENSE) for details.
