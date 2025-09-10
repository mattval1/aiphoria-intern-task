import threading
import logging
import time

logger = logging.getLogger(__name__)

class MemoryStore:
    def __init__(self):
        self.conversations = {}

        # Lock for thread safety
        self._lock = threading.RLock()

    def _create_if_not_exists(self, convo_id: str):
        if convo_id not in self.conversations:
            self.conversations[convo_id] = {
                "public": {},
                "private": {}
            }

    def _deep_merge(self, target: dict, source: dict):
        result = target.copy()

        for key, value in source.items():
            if key in result and isinstance(result[key], dict) and isinstance(value, dict):
                # Merge recursively if it is a dict
                result[key] = self._deep_merge(result[key], value)
            else:
                result[key] = value

        return result

    def get_data(self, convo_id: str, scope: str):
        with self._lock:
            if convo_id not in self.conversations:
                return None
            return self.conversations[convo_id][scope]

    def update_data(self, convo_id: str, new_data: dict, scope: str) -> dict:
        with self._lock:
            thread_name = threading.current_thread().name
            logger.info(f"Thread {thread_name} updating data for {convo_id}/{scope}")

            self._create_if_not_exists(convo_id)

            current_data = self.conversations[convo_id][scope]
            merged_data = self._deep_merge(current_data, new_data)
            self.conversations[convo_id][scope] = merged_data

            return merged_data

    def delete_data(self, convo_id: str, scope: str) -> bool:
        with self._lock:
            if convo_id not in self.conversations:
                return False
            self.conversations[convo_id][scope] = {}
            return True
