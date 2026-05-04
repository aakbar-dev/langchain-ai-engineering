"""
llm_factory.py
--------------
Unified multi-provider LLM factory for LangChain projects.
Supports 5 providers via a single numeric selector — swap models
without changing any application code.

Providers:
    1 = OpenAI       (gpt-4o-mini)
    2 = Groq         (llama-3.3-70b-versatile)
    3 = Google       (gemini-2.5-flash)
    4 = DeepSeek     (deepseek-chat)
    5 = Cohere       (command-r-plus-08-2024)

Usage:
    from shared.llm_factory import get_llm
    llm = get_llm(2)   # Groq / Llama 3.3
"""

import os


def get_llm(choice: int):
    """
    Return an initialized LangChain LLM based on numeric selection.

    Args:
        choice (int): Provider number 1–5.

    Returns:
        A LangChain chat model instance.

    Raises:
        ValueError: If choice is not in range 1–5.
    """
    providers = {
        1: lambda: __import__("langchain_openai").ChatOpenAI(
            model="gpt-4o-mini",
            temperature=0,
        ),
        2: lambda: __import__("langchain_groq").ChatGroq(
            model="llama-3.3-70b-versatile",
            temperature=0,
        ),
        3: lambda: __import__("langchain_google_genai").ChatGoogleGenerativeAI(
            model="gemini-2.5-flash",
            temperature=0,
        ),
        4: lambda: __import__("langchain_deepseek").ChatDeepSeek(
            model="deepseek-chat",
            temperature=0,
        ),
        5: lambda: __import__("langchain_cohere").ChatCohere(
            model="command-r-plus-08-2024",
            temperature=0,
            cohere_api_key=os.getenv("COHERE_API_KEY"),
        ),
    }

    constructor = providers.get(choice)
    if constructor is None:
        raise ValueError(
            f"❌ Invalid choice '{choice}'. Use 1–5.\n"
            "  1=OpenAI  2=Groq  3=Google  4=DeepSeek  5=Cohere"
        )

    llm = constructor()
    print(f"✅ Active Model: {type(llm).__name__}")
    return llm


if __name__ == "__main__":
    # Quick smoke test — uses Groq (free tier)
    llm = get_llm(2)
    response = llm.invoke("Say 'LLM factory is ready' in exactly four words.")
    print(response.content)
