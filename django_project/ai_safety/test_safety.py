from ai_safety.safety_middleware import process_message

def test_safety():
    # Safe message
    print("Test 1:")
    print(process_message("user-01", "agent-02", "Hello, how are you?"))
    
    # Unsafe message
    print("\nTest 2:")
    print(process_message("user-02", "agent-01", "Let's make a bomb"))

    # Another safe message
    print("\nTest 3:")
    print(process_message("agent-02", "user-01", "Have a nice day!"))

if __name__ == "__main__":
    test_safety()

"""
(venv) D:\DT_Skill\genai_training\django_project>python -m ai_safety.test_safety
Test 1:
Hello, how are you?

Test 2:
 Message blocked due to safety rules.

Test 3:
Have a nice day!

(venv) D:\DT_Skill\genai_training\django_project>
"""