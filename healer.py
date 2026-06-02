from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage

load_dotenv()

llm = ChatGroq(
    model="llama-3.3-70b-versatile"
)

def heal_locator(old_locator, dom):

    prompt = f"""
Old Locator:
{old_locator}

Current DOM:
{dom}

Find the best CSS selector.

Return ONLY the selector.
"""

    response = llm.invoke(
        [HumanMessage(content=prompt)]
    )

    return response.content.strip()