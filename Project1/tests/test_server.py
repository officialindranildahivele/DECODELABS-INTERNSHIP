import json
import sys
import threading
import unittest
from functools import partial
from http.server import ThreadingHTTPServer
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen


PROJECT_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_DIR))

from server import ContactHandler


class ContactEndpointTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        handler = partial(ContactHandler, directory=str(PROJECT_DIR))
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
        cls.thread = threading.Thread(target=cls.server.serve_forever)
        cls.thread.start()
        cls.base_url = f"http://127.0.0.1:{cls.server.server_port}"

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join()

    def post_json(self, path, body):
        request = Request(
            f"{self.base_url}{path}",
            data=json.dumps(body).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        return self.send(request)

    def send(self, request):
        try:
            with urlopen(request) as response:
                return response.status, json.loads(response.read())
        except HTTPError as error:
            with error:
                return error.code, json.loads(error.read())

    def test_accepts_a_complete_contact_message(self):
        status, response = self.post_json(
            "/api/contact",
            {
                "name": "Ada",
                "email": "ada@example.com",
                "subject": "Hello",
                "message": "A message",
            },
        )

        self.assertEqual(status, 200)
        self.assertEqual(
            response,
            {"message": "Thanks Ada! Your message has been received."},
        )

    def test_rejects_malformed_json(self):
        request = Request(
            f"{self.base_url}/api/contact",
            data=b"{",
            headers={"Content-Type": "application/json"},
            method="POST",
        )

        status, response = self.send(request)

        self.assertEqual(status, 400)
        self.assertEqual(response, {"message": "Invalid request body."})

    def test_rejects_incomplete_contact_message(self):
        status, response = self.post_json(
            "/api/contact",
            {"name": "Ada", "email": "ada@example.com"},
        )

        self.assertEqual(status, 400)
        self.assertEqual(
            response,
            {"message": "Please complete all fields before sending."},
        )

    def test_returns_not_found_for_unknown_post_route(self):
        status, response = self.post_json("/api/unknown", {})

        self.assertEqual(status, 404)
        self.assertEqual(response, {"message": "Not found."})


if __name__ == "__main__":
    unittest.main()
