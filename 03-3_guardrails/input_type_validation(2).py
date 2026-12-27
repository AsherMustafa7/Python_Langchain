
MAX_INPUT_LENGTH = 500


def validate_user_input(user_input):

    # Check 1: Is the input a string?
    if not isinstance(user_input, str):
        return False, "Input must be a string."

    # Check 2: Is the input empty?
    if not user_input:
        return False, "Input cannot be empty."

    # Check 3: Does the input contain only whitespace?
    if not user_input.strip():
        return False, "Input cannot contain only whitespace."

    # Check 4: Is the input too long?
    if len(user_input) > MAX_INPUT_LENGTH:
        return False, "Input exceeds the maximum allowed length."

    return True, "Input is valid."


# Test inputs
test_inputs = [
    "Where is my order?",
    "",
    "       ",
    12345,
    None,
    ["Where is my order?"],
    "A" * 501
]

for user_input in test_inputs:

    is_valid, validation_message = validate_user_input(user_input)

    print(f"\nInput: {user_input}")
    print(f"Valid: {is_valid}")
    print(f"Message: {validation_message}")
