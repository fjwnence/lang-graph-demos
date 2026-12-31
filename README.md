# Dual-Agent Crosstalk 双人相声

The smallest multi-agent example on LangGraph: two agents （逗哏 throws
setups, 捧哏拆台）, two system prompts, one shared history, alternating
turns. Termination is a hard turn cap in code, not a magic word from
the model.

## Tech stack

- **Python 3.11+**
- **LangGraph** — explicit state graph orchestration (nodes, edges,
  conditional routing, checkpointing, human-in-the-loop interrupts)
- **langchain-openai** — `ChatOpenAI` client pointed at any
  OpenAI-compatible endpoint via `base_url`
- **DeepSeek API** (`deepseek-flash`, `https://api.deepseek.com`) —
  OpenAI-compatible chat completions; API key via environment variable
  only, never in code or chat
- **MIT License**

Why LangGraph: the graph is authored by us, so control flow and failure
semantics stay in our hands. Compatibility commitments held since 1.0,
and checkpoint + interrupt make human approval a first-class step —
exactly what a permission gate needs.

## Course content

Built while studying DeepLearning.AI **AI Agentic Design Patterns**
(originally taught with AutoGen, now archived upstream). Patterns are
rebuilt framework-light so they survive framework churn:

1. **Multi-agent collaboration** — two agent personas as graph nodes
   sharing one history (this repo)
2. **Reflection** — writer proposes, critic attacks, writer revises;
   feedback-signal quality decides its value
3. **Planning** — decompose, execute, observe, replan (ReAct loop)
4. **Tool Use** — model proposes calls, deterministic code validates
5. **Sequential / parallel / group chats** — topology selection by
   dependency, independence, or negotiation

Core security lesson running through the course work: probability text
may propose, but only structured state and deterministic code may
authorize. Control signals (approve/block, loop/end) never travel
through model output — termination by magic word is an injection
surface, so this example ends on a hard turn cap instead.

## Run

```bash
pip install -r requirements.txt
python crosstalk.py --mock          # offline, no key, no spend
export DEEPSEEK_API_KEY="your key"  # real model via DeepSeek API
python crosstalk.py
```

## License

MIT
