from consumer import Consumer, ConsumerLoadError, ConsumerSaveError
from our_persister import _PersisterLike, KeyNotFoundError, SaveException
import unittest
from unittest.mock import MagicMock

class TestConsumer(unittest.TestCase):
    def setUp(self):
        self.mock_persister = MagicMock(spec=_PersisterLike)
        self.consumer = Consumer(persister=self.mock_persister)

        self.empty_mock_persister = MagicMock(spec=_PersisterLike)
        self.empty_mock_persister.load.side_effect = KeyNotFoundError("Key not found")


    def test_get_data(self):
        self.mock_persister.load.return_value = "data_value"
        result = self.consumer.get_data("data_key")
        self.mock_persister.load.assert_called_once_with("data_key")
        self.assertEqual(result, "data_value")

    def test_get_data_key_not_found(self):
        consumer_with_empty_persister = Consumer(persister=self.empty_mock_persister)

        with self.assertRaises(ConsumerLoadError):
            _ = consumer_with_empty_persister.get_data("nonexistent_key")

        self.empty_mock_persister.load.assert_called_once_with("nonexistent_key")

    def test_set_data(self):
        self.consumer.set_data("data_key", "data_value")
        self.mock_persister.save.assert_called_once_with("data_key", "data_value")

    def test_set_data_fails(self):
        broken_persister = MagicMock(spec=_PersisterLike)
        consumer_with_bad_luck = Consumer(persister=broken_persister)
        broken_persister.save.side_effect = SaveException("failed to save")
        
        with self.assertRaises(ConsumerSaveError):
            consumer_with_bad_luck.set_data("key", "value")
        broken_persister.save.assert_called_once_with("key", "value")

