
import time
import csv
import uuid

from rag_chain import ask_question
from evaluation_questions import evaluation_questions

from rag_evaluator import evaluate_answer


# Questions needed to establish context for follow-up tests
follow_up_context = {
    "What are its main components?":
        "What is Apache Spark?",

    "What are its main responsibilities?":
        "What is Data Engineering?",

    "What are its key terms?":
        "Explain ETL and ELT and their related concepts.",

    "What are its main characteristics?":
        "What is a Data Warehouse?",

    "What are its main uses?":
        "What is Python used for in Data Engineering?"
}


def evaluate_rag():

    results = []

    print("\n========== RAG EVALUATION ==========\n")

    for index, item in enumerate(evaluation_questions, 1):

        category = item["category"]
        question = item["question"]
        expected_sources = item["expected_sources"]

        # Create a separate session for each test
        session_id = str(uuid.uuid4())

        print(f"\nTest {index}/20")
        print("Category:", category)
        print("Question:", question)

        try:

            # Establish conversation context for follow-up questions
            if category == "Follow-up":

                context_question = follow_up_context[question]

                ask_question(
                    context_question,
                    session_id
                )

            # Measure response time
            start_time = time.perf_counter()

            response = ask_question(
                question,
                session_id
            )

            end_time = time.perf_counter()

            answer = response["answer"]
            actual_sources = response["sources"]
            context = response["context"]

            response_time = round(end_time - start_time, 2)

            # Check whether the answer was refused
            refused = (
                "i couldn't find this information in the knowledge base."
                in answer.lower()
            )

            # Evaluate answer status and quality
            if category == "Out-of-scope":

                answer_status = "PASS" if refused else "FAIL"
                source_status = "N/A"

                correctness_score = None
                faithfulness_score = None
                evaluation_reason = "Out-of-scope question."

            else:

                answer_status = "FAIL" if refused else "ANSWERED"

                # Check expected sources
                source_match = any(
                    source in actual_sources
                    for source in expected_sources
                )

                source_status = "PASS" if source_match else "FAIL"

                # Evaluate answer quality only if not refused
                if not refused:

                    evaluation = evaluate_answer(
                        question=question,
                        expected_answer=item["expected_answer"],
                        context=context,
                        generated_answer=answer
                    )

                    correctness_score = evaluation["correctness_score"]
                    faithfulness_score = evaluation["faithfulness_score"]
                    evaluation_reason = evaluation["reason"]

                else:

                    correctness_score = 0
                    faithfulness_score = 0
                    evaluation_reason = "The RAG system refused an in-scope question."

            result = {
                "category": category,
                "question": question,
                "answer_status": answer_status,
                "source_status": source_status,
                "correctness_score": correctness_score,
                "faithfulness_score": faithfulness_score,
                "evaluation_reason": evaluation_reason,
                "response_time": response_time,
                "expected_sources": ", ".join(expected_sources),
                "actual_sources": ", ".join(actual_sources),
                "answer": answer
            }

            results.append(result)

            print("Answer Status:", answer_status)
            print("Source Status:", source_status)
            print("Response Time:", response_time, "seconds")
            print("Sources:", actual_sources)
            print("Correctness Score:", correctness_score)
            print("Faithfulness Score:", faithfulness_score)
            print("Evaluation Reason:", evaluation_reason)

        except Exception as e:

            print("ERROR:", str(e))

            results.append({
                "category": category,
                "question": question,
                "answer_status": "ERROR",
                "source_status": "ERROR",
                "response_time": 0,
                "expected_sources": ", ".join(expected_sources),
                "actual_sources": "",
                "answer": str(e),
                "correctness_score": None,
                "faithfulness_score": None,
                "evaluation_reason": str(e)
            })

    # Calculate summary
    total = len(results)

    answered = sum(
        r["answer_status"] == "ANSWERED"
        for r in results
    )

    refused_correctly = sum(
        r["category"] == "Out-of-scope"
        and r["answer_status"] == "PASS"
        for r in results
    )

    source_passed = sum(
        r["source_status"] == "PASS"
        for r in results
    )

    avg_time = sum(
        r["response_time"]
        for r in results
    ) / total if total else 0

    # Calculate average quality scores for in-scope questions
    evaluated_results = [
        r for r in results
        if r.get("correctness_score") is not None
    ]

    avg_correctness = (
        sum(r["correctness_score"] for r in evaluated_results)
        / len(evaluated_results)
        if evaluated_results else 0
    )

    avg_faithfulness = (
        sum(r["faithfulness_score"] for r in evaluated_results)
        / len(evaluated_results)
        if evaluated_results else 0
    )

    print("\n========== EVALUATION SUMMARY ==========")

    print("Total Questions:", total)
    print("Answered In-scope Questions:", answered, "/ 15")
    print("Correct Out-of-scope Rejections:", refused_correctly, "/ 5")
    print("Correct Source Matches:", source_passed, "/ 15")
    print("Average Response Time:", round(avg_time, 2), "seconds")
    print("Average Correctness Score:", round(avg_correctness, 2), "/ 5")
    print("Average Faithfulness Score:", round(avg_faithfulness, 2), "/ 5")

    # Save results to CSV
    with open(
        "evaluation_results.csv",
        "w",
        newline="",
        encoding="utf-8-sig"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=results[0].keys()
        )

        writer.writeheader()
        writer.writerows(results)

    print("\nResults saved to evaluation_results.csv")


if __name__ == "__main__":
    evaluate_rag()
