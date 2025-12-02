from unittest.mock import MagicMock
import unittest
import our_persister
class TestOurPersister(unittest.TestCase):
    def setUp(self):
        self.mock_backend = MagicMock(spec=our_persister._PersisterLike)        
        self.persister = our_persister.OurPersister(backend=self.mock_backend)

        self.empty_backend = MagicMock(spec=our_persister._PersisterLike)        
        self.empty_persister = our_persister.OurPersister(backend=self.empty_backend)
        self.empty_backend.load.side_effect = KeyError("Key not found")

    def test_save(self):
        p = self.persister
        p.save("test_key", "test_value")
        self.mock_backend.save.assert_called_once_with("test_key", "test_value")

    def test_save_fails(self):
        backend_mock = MagicMock(spec=our_persister._PersisterLike)
        backend_mock.save.return_value = False

        persister = our_persister.OurPersister(backend=backend_mock)
        with self.assertRaises(our_persister.SaveException):
            persister.save("key", "value")

        backend_mock.save.assert_called_once_with("key", "value")

    def test_load_key_exists(self):
        p = self.persister
        self.mock_backend.load.return_value = "mocked_value"
        result = p.load("test_key")
        self.mock_backend.load.assert_called_once_with("test_key")
        self.assertEqual(result, "mocked_value")

    def test_load_key_not_exists(self):
        persister = self.empty_persister

        with self.assertRaises(our_persister.KeyNotFoundError):
            _ = persister.load("nonexistent_key")

        self.empty_backend.load.assert_called_once_with("nonexistent_key")


if __name__ == "__main__":
    unittest.main()

