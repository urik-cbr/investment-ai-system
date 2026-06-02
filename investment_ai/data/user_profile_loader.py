import json
from investment_ai.config.settings import USER_PROFILE_FILE
from investment_ai.schemas.user_profile import UserProfile


def load_user_profile() -> UserProfile:
    with open(USER_PROFILE_FILE, encoding="utf-8") as f:
        data = json.load(f)
    return UserProfile.model_validate(data)
