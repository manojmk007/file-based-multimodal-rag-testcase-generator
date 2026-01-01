def validate_output(output):
    required_fields = [
        "Use Case Title",
        "Goal",
        "Preconditions",
        "Steps",
        "Expected Results"
    ]
    return all(field in output for field in required_fields)
