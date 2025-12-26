
def build_decision(question, agent_outputs, judge_scores):
    return {
        "question": question,
        "selected_answer": "agent_b",
        "confidence": 0.85,
        "risks": ["Bias", "Over-reliance on automation"],
        "citations": agent_outputs["agent_b"]["citations"]
    }
