class FictionalPersister:
    def __init__(self, storage_path):
        self.storage_path = storage_path
        # in-memory key/value store
        self._store = {}

    # write a value at a specified key
    def save(self, key, data):
        self._store[key] = data
        print(f"Saving key={key} to {self.storage_path}: {data}")
        return True

    # alias for save
    def set(self, key, data):
        return self.save(key, data)

    # return value for a specified key; if no key provided, return whole store
    def load(self, key=None):
        if key is None:
            print(f"Loading entire store from {self.storage_path}")
            return dict(self._store)
        print(f"Loading key={key} from {self.storage_path}")
        if key not in self._store:
            print(f"Key={key} not found at {self.storage_path}")
            raise KeyError(f"Key '{key}' not found")
        return self._store.get(key)

    # alias for load of a specific key
    def get(self, key):
        return self.load(key)

    def delete(self, key):
        if key in self._store:
            del self._store[key]
            print(f"Deleted key={key} from {self.storage_path}")
            return True
        print(f"Key={key} not found at {self.storage_path}")
        return False

    def update(self, key, data):
        if key in self._store:
            self._store[key] = data
            print(f"Updated key={key} at {self.storage_path} with: {data}")
            return True
        print(f"Key={key} not found at {self.storage_path}; update skipped")
        return False

    def exists(self, key):
        exists = key in self._store
        print(f"Checking if key={key} exists at {self.storage_path}: {exists}")
        return exists

    def list_all(self):
        print(f"Listing all keys at {self.storage_path}")
        return list(self._store.keys())

    def clear(self):
        self._store.clear()
        print(f"Clearing all data at {self.storage_path}")
        return True

    def backup(self, backup_path):
        print(f"Backing up data from {self.storage_path} to {backup_path}")
        return True

    def restore(self, backup_path):
        print(f"Restoring data to {self.storage_path} from {backup_path}")
        return True

    def get_metadata(self):
        print(f"Getting metadata for data at {self.storage_path}")
        return {"size": f"{len(self._store)} items", "created": "2024-01-01"}

    def set_metadata(self, metadata):
        print(f"Setting metadata for data at {self.storage_path} to: {metadata}")
        return True
