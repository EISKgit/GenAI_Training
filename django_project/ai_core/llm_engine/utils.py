def test_groq_with_tracker():
    from .groq_llm import get_groq_engine

    prompt_template = "Explain the concept of {topic} in simple terms."
    input_vars = {"topic": "quantum computing"}

    engine = get_groq_engine(user_id="user_101")
    response = engine.run(prompt_template, input_vars)

    print("LLM Response:", response)
