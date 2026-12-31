"""A tiny, single-threaded LRU cache for the interview planning demo."""

from collections import OrderedDict
import unittest


class LRUCache:
    """Keep up to capacity keys, ordered from least to most recently used."""

    def __init__(self, capacity: int):
        if capacity < 1:
            raise ValueError("capacity must be positive")
        self.capacity = capacity
        self._items = OrderedDict()

    def get(self, key):
        value = self._items[key]
        self._items.move_to_end(key)
        return value

    def put(self, key, value):
        self._items[key] = value
        self._items.move_to_end(key)
        if len(self._items) > self.capacity:
            self._items.popitem(last=False)


class CacheTests(unittest.TestCase):
    def test_read_refreshes_recency(self):
        cache = LRUCache(2)
        cache.put("A", 1)
        cache.put("B", 2)
        self.assertEqual(cache.get("A"), 1)
        cache.put("C", 3)
        with self.assertRaises(KeyError):
            cache.get("B")

    def test_overwrite_refreshes_recency(self):
        cache = LRUCache(2)
        cache.put("A", 1)
        cache.put("B", 2)
        cache.put("A", 9)
        cache.put("C", 3)
        self.assertEqual(cache.get("A"), 9)
        with self.assertRaises(KeyError):
            cache.get("B")

    def test_invalid_capacity(self):
        with self.assertRaises(ValueError):
            LRUCache(0)


if __name__ == "__main__":
    unittest.main()
