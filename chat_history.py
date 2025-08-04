<<<<<<< HEAD
# chat_history.py
"""
Utility module to persist chat history locally in JSON format.

Each record is stored as a dictionary with keys:
    - timestamp (UTC ISO-8601 string)
    - user       (str) – original user prompt
    - assistant  (str) – assistant response

Public API:
    load_history()            -> list[dict]
    save_history(history)     -> None
    add_to_history(user_input, assistant_response) -> None
"""

import json
import os
from datetime import datetime
from typing import List, Dict

CHAT_HISTORY_FILE = "chat_history.json"


def load_history() -> List[Dict]:
    """Return the full chat history as a list. Create an empty file if missing."""
    if not os.path.exists(CHAT_HISTORY_FILE):
        return []
    try:
        with open(CHAT_HISTORY_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        # Corrupt or unreadable file - start afresh
        return []


def save_history(history: List[Dict]) -> None:
    """Persist the supplied history list to disk (pretty-printed)."""
    with open(CHAT_HISTORY_FILE, "w", encoding="utf-8") as f:
        json.dump(history, f, ensure_ascii=False, indent=2)


def add_to_history(user_input: str, assistant_response: str, max_history: int = 4) -> None:
    history = load_history()
    history.append(
        {
            "timestamp": datetime.utcnow().isoformat(timespec="seconds") + "Z",
            "user": user_input,
            "assistant": assistant_response,
        }
    )
    history = history[-max_history:]
    save_history(history)

=======
# chat_history.py
"""
Utility module to persist chat history locally in JSON format.

Each record is stored as a dictionary with keys:
    - timestamp (UTC ISO-8601 string)
    - user       (str) – original user prompt
    - assistant  (str) – assistant response

Public API:
    load_history()            -> list[dict]
    save_history(history)     -> None
    add_to_history(user_input, assistant_response) -> None
"""

import json
import os
from datetime import datetime
from typing import List, Dict

CHAT_HISTORY_FILE = "chat_history.json"


def load_history() -> List[Dict]:
    """Return the full chat history as a list. Create an empty file if missing."""
    if not os.path.exists(CHAT_HISTORY_FILE):
        return []
    try:
        with open(CHAT_HISTORY_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        # Corrupt or unreadable file - start afresh
        return []


def save_history(history: List[Dict]) -> None:
    """Persist the supplied history list to disk (pretty-printed)."""
    with open(CHAT_HISTORY_FILE, "w", encoding="utf-8") as f:
        json.dump(history, f, ensure_ascii=False, indent=2)


def add_to_history(user_input: str, assistant_response: str, max_history: int = 4) -> None:
    history = load_history()
    history.append(
        {
            "timestamp": datetime.utcnow().isoformat(timespec="seconds") + "Z",
            "user": user_input,
            "assistant": assistant_response,
        }
    )
    history = history[-max_history:]
    save_history(history)

>>>>>>> 4069ccd2cc180ad1336fd10bf4716dfb4ebf643b
