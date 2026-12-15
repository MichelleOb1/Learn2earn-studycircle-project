# Day 14: Boolean Logic & Guard Conditions (4 Input Combinations)


def validate_session(minutes, topic):

    has_valid_minutes = minutes > 0

    has_valid_topic = topic.strip() != ""



    # Guard condition: reject immediately if BOTH are not true
    if not has_valid_minutes or not has_valid_topic:

        return "Invalid session: Enter positive minutes and a non-empty topic."

    return f"Valid session logged: {topic.strip()} ({minutes} mins)"
# Testing all 4 combinations of inputs:

print("1. Valid minutes + Valid topic   :", validate_session(45, "Python Loops"))

print("2. Valid minutes + Empty topic   :", validate_session(30, "   "))

print("3. Invalid minutes + Valid topic :", validate_session(-10, "Variables"))

print("4. Invalid minutes + Empty topic :", validate_session(0, ""))