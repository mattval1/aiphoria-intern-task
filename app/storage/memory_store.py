class MemoryStore:
    def __init__(self):
        self.conversations = {}

    def _check_convo_exists(self, convo_id: str):
        if convo_id not in self.conversations:
            self.conversations[convo_id] = {
                "public": {},
                "private": {}
            }

    def get_public_data(self, convo_id: str):
        if convo_id not in self.conversations:
            return None
        return self.conversations[convo_id]["public"]

    def get_private_data(self, convo_id: str):
        if convo_id not in self.conversations:
            return None
        return self.conversations[convo_id]["private"]

    def _deep_merge(self, target: dict, source: dict):
        result = target.copy()

        for key, value in source.items():
            if key in result and isinstance(result[key], dict) and isinstance(value, dict):
                # Merge recursively if it is a dict
                result[key] = self._deep_merge(result[key], value)
            else:
                result[key] = value

        return result

    def update_public_data(self, convo_id: str, new_data: dict) -> dict:
        # Update public data using recusive merge
        self._check_convo_exists(convo_id)

        current_data = self.conversations[convo_id]["public"]
        merged_data = self._deep_merge(current_data, new_data)
        self.conversations[convo_id]["public"] = merged_data

        return merged_data

    def update_private_data(self, convo_id: str, new_data: dict) -> dict:
        self._check_convo_exists(convo_id)

        current_data = self.conversations[convo_id]["private"]
        merged_data = self._deep_merge(current_data, new_data)
        self.conversations[convo_id]["private"] = merged_data

        return merged_data

    def delete_public_data(self, convo_id: str) -> bool:
        if convo_id not in self.conversations:
            return False
        self.conversations[convo_id]["public"] = {}
        return True

    def delete_private_data(self, convo_id: str) -> bool:
        if convo_id not in self.conversations:
            return False
        self.conversations[convo_id]["private"] = {}
        return True

# Temporary test
'''
if __name__ == "__main__":
    store = MemoryStore()

    print("Testing deep merge..")

    result1 = store.update_public_data("test_convo", {
        "foo": "bar",
        "k2": {"sk3": 15, "sk4": None},
        "k3": [1, 2, 3, "foo"]
    })
    print("1st update: ", result1)

    result2 = store.update_public_data("test_convo", {
        "k2": {"sk4": "val4", "sk5": 42},
        "k3": None,
        "k10": "val10"
    })
    print("2nd update: ", result2)

    data = store.get_public_data("test_convo")
    print("Get public data:", data)
'''