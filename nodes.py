from pydantic import BaseModel
from models import model
from state import State
from database import retriever
from agents import agent


class RewrittenQuery(BaseModel):
    query: str


def rewrite_query(state: State) -> dict:
    """Rewrite the user query for better retrieval."""
    system_prompt = """Rewrite this query to retrieve relevant WNBA
    information.

    The knowledge base contains: team roasters, game results with scores,
    and player statistics (PPG, RPG, APG).
    Focus on specific player names, team names, or stat categories mentioned.
    """
    response = model.with_structured_output(RewrittenQuery).invoke(
        [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": state["question"]},
        ]
    )

    return {"rewritten_query": response.query}


def retrieve(state: State) -> dict:
    """Retrieve documents based on the rewritten query."""
    docs = retriever.invoke(state["rewritten_query"])

    return {"documents": [doc.page_content for doc in docs]}


def call_agent(state: State) -> dict:
    """Generate answer using retrieved context."""
    context = "\n\n".join(state["documents"])
    prompt = f"Context: \n{context}\n\nQuestion: {state['question']}"

    response = agent.invoke({"messages": [{"role": "user", "content": prompt}]})

    return {"answer": response["messages"][-1].content_blocks}
