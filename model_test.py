
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

try:
    llm = ChatGroq(
        model="openai/gpt-oss-20b",
        temperature=0
    )

    response = llm.invoke("Say hello in one sentence.")

    print("Model is available!")
    print(response.content)

except Exception as e:
    print("Model test failed!")
    print(e)
