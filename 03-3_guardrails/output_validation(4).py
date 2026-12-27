
MAX_OUTPUT_WORDS = 100

PROHIBITED_PHRASES = [
    "your password is",
    "your api key is",
    "confidential information:"
]


def validate_model_output(model_output):

    # Check 1: Is the output a string?
    if not isinstance(model_output, str):
        return False, "Model output must be a string."

    # Check 2: Is the output empty?
    if not model_output.strip():
        return False, "Model returned an empty response."

    # Check 3: Is the output within the word limit?
    output_word_count = len(model_output.split())

    if output_word_count > MAX_OUTPUT_WORDS:
        return False, "Model output exceeds the word limit."

    # Check 4: Does the output contain prohibited phrases?
    normalized_output = model_output.lower()

    for prohibited_phrase in PROHIBITED_PHRASES:
        if prohibited_phrase in normalized_output:
            return False, "Model output contains prohibited content."

    return True, "Model output is valid."


# Simulated model responses
model_outputs = [
    "Your order is currently being processed.",
    "",
    "Your password is ABC123. Please keep it safe.",
    "A" * 600,
    None
]


for model_output in model_outputs:

    is_valid, validation_message = validate_model_output(model_output)

    print("\nModel Output:", model_output)
    print("Valid:", is_valid)
    print("Message:", validation_message)
