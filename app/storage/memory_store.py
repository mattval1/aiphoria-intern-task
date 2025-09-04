class MemoryStore:
    def __init__(self):
        self.conversations = {}

    def _check_convo_exists(self, convo_id: str):
        if convo_id in self.conversations:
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

        pass