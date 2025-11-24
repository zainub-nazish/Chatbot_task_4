import json
import os

# Placeholder for the tool decorator.
# The actual decorator from openai-agents might be different.
# If an ImportError or AttributeError occurs later, this will need to be adjusted.
def tool(func):
    """Placeholder tool decorator."""
    func.is_tool = True # Custom attribute to mark it as a tool for potential later detection
    return func

USER_PROFILE_PATH = "user_profile.json"

@tool
def read_user_profile():
    """
    Reads the user profile from user_profile.json.
    Returns a dictionary of user profile data, or an empty dictionary if the file doesn't exist or is empty/corrupted.
    """
    if not os.path.exists(USER_PROFILE_PATH):
        return {}
    try:
        with open(USER_PROFILE_PATH, 'r') as f:
            return json.load(f)
    except (json.JSONDecodeError, FileNotFoundError):
        # Handle cases where the file is empty or contains invalid JSON
        return {}

@tool
def update_user_profile(key: str, value: str):
    """
    Updates a specific key-value pair in the user profile and saves it to user_profile.json.
    """
    profile = read_user_profile()
    profile[key] = value
    with open(USER_PROFILE_PATH, 'w') as f:
        json.dump(profile, f, indent=4)
    return f"User profile updated: {key} = {value}"
