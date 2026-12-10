import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from pydantic import SecretStr

_ = load_dotenv(override=True)

def pick_llm(level: str) -> ChatGroq:
    """Picks the appropriate active Groq LLM based on question complexity."""
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise ValueError("GROQ_API_KEY is missing or empty! Check your .env file.")

    level = level.lower()
    if level == "low":
        model_name = "openai/gpt-oss-20b"
    elif level == "medium":
        model_name = "qwen/qwen3.8-27b"
    elif level == "high":
        model_name = "openai/gpt-oss-120b"
    else:
        raise ValueError(f"Unsupported level: {level}")

    return ChatGroq(
        model=model_name,
        api_key=SecretStr(api_key),
        temperature=0,
    )

if __name__ == "__main__":
    # Example usage
    llm_obj = pick_llm("low")
    response = llm_obj.invoke("What is the capital of India?")
    print(response.content)
