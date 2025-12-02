from our_persister import OurPersister, SaveException, KeyNotFoundError

class ConsumerLoadError(Exception):
    pass

class ConsumerSaveError(Exception):
    pass

class Consumer:
    def __init__(self, persister: OurPersister) -> None:
        self._persister = persister

    def get_data(self, key: str) -> any:
        try:
            value = self._persister.load(key)
        except KeyNotFoundError as e:
            raise ConsumerLoadError(e)
        return value

    def set_data(self, key: str, value: any) -> None:
        try:
            self._persister.save(key, value)
        except SaveException as e:
            raise ConsumerSaveError(e)