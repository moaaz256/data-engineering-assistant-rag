
import json

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from dotenv import load_dotenv

load_dotenv()


# Initialize evaluation model
evaluator_llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0
)


# Evaluation prompt
evaluation_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are an expert evaluator for a Retrieval-Augmented Generation (RAG) system.

        Evaluate the generated answer using the reference answer and retrieved context.

        Score the answer on two dimensions:

        1. Correctness Score (1-5):
           Compare the generated answer with the expected answer.
           5 = Completely correct.
           4 = Mostly correct with minor omissions.
           3 = Partially correct.
           2 = Mostly incorrect.
           1 = Completely incorrect.

        2. Faithfulness Score (1-5):
           Check whether every factual claim in the generated answer
           is supported by the retrieved context.
           5 = All claims are supported.
           4 = Almost all claims are supported.
           3 = Some claims are unsupported.
           2 = Many claims are unsupported.
           1 = The answer is mostly unsupported.

        Important:
        - Do not reward an answer for information absent from the context.
        - Do not require identical wording.
        - Evaluate meaning, not exact phrases.
        - Use only the provided information.
        - Return ONLY valid JSON.
        
        Required JSON format:
        {{
            "correctness_score": 1,
            "faithfulness_score": 1,
            "reason": "Short explanation"
        }}
        """
    ),
    (
        "human",
        """
        Question:
        {question}

        Expected Answer:
        {expected_answer}

        Retrieved Context:
        {context}

        Generated Answer:
        {generated_answer}
        """
    )
])


# Build evaluation chain
evaluation_chain = evaluation_prompt | evaluator_llm | StrOutputParser()


def evaluate_answer(
    question,
    expected_answer,
    context,
    generated_answer
):

    result = evaluation_chain.invoke({
        "question": question,
        "expected_answer": expected_answer,
        "context": context,
        "generated_answer": generated_answer
    })

    # Extract JSON from model response
    result = result.strip()

    if result.startswith("```"):
        result = result.split("```")[1]

        if result.startswith("json"):
            result = result[4:]

    evaluation = json.loads(result.strip())

    return evaluation


if __name__ == "__main__":

    result = evaluate_answer(
        question="What is Apache Spark?",
        expected_answer="Apache Spark is an open-source distributed data processing engine.",
        context="Apache Spark is an open-source engine for distributed data processing.",
        generated_answer="Apache Spark is an open-source distributed data processing engine."
    )

    print(result)
