"""Two-agent crosstalk (双人相声) on LangGraph.

The smallest multi-agent example: two agents, two system prompts, one
shared history, alternating turns. 逗哏 throws setups and boasts;
捧哏拆台 with common sense.

Termination is a hard turn cap in code, not a magic word from the model.

Run offline (no key, no spend):
    python crosstalk.py --mock
Run with DeepSeek (key stays in your terminal, never in chat):
    export DEEPSEEK_API_KEY="your key"
    python crosstalk.py
"""

import os
import sys
from typing import TypedDict

from langgraph.graph import END, START, StateGraph

MAX_TURNS = 6  # the stop button belongs to the loop, not the model

AGENTS = [
    (
        "逗哏",
        "你是一名相声逗哏，负责抛包袱、吹牛、把话说满。"
        "每句不超过两行，结尾留一个钩子给捧哏接。",
    ),
    (
        "捧哏",
        "你是一名相声捧哏，负责拆台、追问、用常识戳破逗哏。"
        "每句不超过两行，语气无奈但配合。",
    ),
]

MOCK_LINES = [
    "我跟你说，我们 multi-agent 架构可先进了，两个 AI 聊天就能把活儿干了！",
    "哦？那谁干活啊？",
    "它提议，我批评，它再改。Reflection！自我检查外化成对话！",
    "听着像俩人开会。开会的人越多，活儿干得越少。",
    "你不懂，这叫星形拓扑，中心调度，秩序井然！",
    "中心要是个模型，秩序就是它今天的心情。得，我看还是权限门靠谱。",
]


class State(TypedDict):
    history: list[dict]
    turn: int


MOCK = "--mock" in sys.argv
_model = None
if not MOCK:
    from langchain_openai import ChatOpenAI

    _model = ChatOpenAI(
        model="deepseek-flash",
        base_url="https://api.deepseek.com",
        api_key=os.environ["DEEPSEEK_API_KEY"],
        temperature=0.9,
    )


def speak(state: State) -> State:
    name, system = AGENTS[state["turn"] % 2]
    if MOCK:
        line = MOCK_LINES[state["turn"] % len(MOCK_LINES)]
    else:
        resp = _model.invoke(
            [{"role": "system", "content": system}] + state["history"]
        )
        line = resp.content
    print(f"{name}：{line}")
    return {
        "history": state["history"] + [{"role": "assistant", "content": line}],
        "turn": state["turn"] + 1,
    }


def route(state: State) -> str:
    return END if state["turn"] >= MAX_TURNS else "speak"


graph = StateGraph(State)
graph.add_node("speak", speak)
graph.add_edge(START, "speak")
graph.add_conditional_edges("speak", route, {"speak": "speak", END: END})
app = graph.compile()

if __name__ == "__main__":
    app.invoke({"history": [{"role": "user", "content": "开始吧，聊聊 multi-agent。"}], "turn": 0})
