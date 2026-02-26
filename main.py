import google.generativeai as genai

# -----------------------------
# CONFIGURATION
# -----------------------------

genai.configure(api_key="AIzaSyAwIUykDpuPnvKfucXGLqsF7vtfiuV6Q7s")

model = genai.GenerativeModel("gemini-2.5-flash")  # Stable model

# -----------------------------
# MEMORY (State Layer)
# -----------------------------

memory = []

def save_memory(role, content):
    memory.append({"role": role, "content": content})

def get_memory():
    return memory

# -----------------------------
# INTELLIGENCE (LLM Layer)
# -----------------------------

def call_llm(messages):
    try:
        prompt = ""

        for msg in messages:
            prompt += f"{msg['role']}: {msg['content']}\n"

        response = model.generate_content(prompt)
        return response.text

    except Exception as e:
        return f"LLM Error: {str(e)}"

# -----------------------------
# DECISION LAYER (Routing Logic)
# -----------------------------

def detect_intent(user_input):
    text = user_input.lower()

    if "error" in text or "exception" in text:
        return "debugging"

    if "write" in text or "generate" in text or "code" in text or "optimize" in text or "refactor" in text:
        return "code_generation"

    return "general"

# -----------------------------
# TOOLS (Action Layer)
# -----------------------------

def execute_python(code):
    try:
        local_scope = {}
        exec(code, {}, local_scope)
        return "Execution successful"
    except Exception as e:
        return f"Execution error: {str(e)}"

# -----------------------------
# VALIDATION (Reliability Layer)
# -----------------------------

def validate_result(result):
    if "error" in result.lower():
        return False
    return True

# -----------------------------
# AGENT CONTROLLER
# -----------------------------

def handle_request(user_input):

    save_memory("user", user_input)

    intent = detect_intent(user_input)

    system_prompt = (
        "You are a coding AI agent.\n"
        "When asked to optimize or refactor code, assume the provided code snippet is COMPLETE and contains all necessary parts.\n"
        "Analyze the FULL code block thoroughly before making any changes.\n"
        "If the request involves programming, generate only valid Python code.\n"
        "Do not include explanations unless asked.\n"
        "Be concise and correct."
    )

    messages = [
        {"role": "system", "content": system_prompt},
        *get_memory()
    ]

    llm_output = call_llm(messages)

    if intent == "code_generation":
        result = llm_output

    elif intent == "debugging":
        result = f"Debugging suggestion:\n{llm_output}"

    else:
        result = llm_output

    is_valid = validate_result(result)

    if not is_valid:
        correction_prompt = "Fix the following issue:\n" + result

        correction = call_llm([
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": correction_prompt}
        ])

        result = correction

    save_memory("assistant", result)

    return result

# -----------------------------
# MAIN LOOP
# -----------------------------

if __name__ == "__main__":
    print("✅ Gemini-Based AI Coding Agent Started (type 'exit' to quit)\n")

    while True:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            break

        response = handle_request(user_input)

        print("\nAgent:\n", response)
        print("\n" + "-" * 50 + "\n")