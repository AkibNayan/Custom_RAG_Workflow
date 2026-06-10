from typing import TypedDict


class State(TypedDict):
    question: str
    rewritten_query: str
    documents: list[str]
    answer: str

