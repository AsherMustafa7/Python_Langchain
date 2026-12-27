
MAX_INPUT_LENGTH = 500


def validate_user_input(user_input):

    # Check 1: Is the input empty?
    if not user_input:
        return False, "Input cannot be empty."

    # Check 2: Does the input contain only whitespace?
    if not user_input.strip():
        return False, "Input cannot contain only whitespace."

    # Check 3: Is the input too long?
    if len(user_input) > MAX_INPUT_LENGTH:
        return False, "Input exceeds the maximum allowed length."

    return True, "Input is valid."


# Simulate user input
user_input = "Where is my order?"

is_valid, validation_message = validate_user_input(user_input)

if is_valid:
    print("Validation successful:", validation_message)
    print("Sending input to the LLM...")
else:
    print("Validation failed:", validation_message)
    print("Request rejected.")
