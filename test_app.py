import unittest

from app import app


class LibraryPreview(unittest.TestCase):
    def test_preview_serves_local_library(self):
        with app.test_client() as client:
            response = client.get("/")
            self.assertEqual(response.status_code, 200)
            self.assertIn(b"Song 2.1", response.data)
            self.assertNotIn(b'<input type="password"', response.data)
            self.assertEqual(client.post("/").status_code, 405)
