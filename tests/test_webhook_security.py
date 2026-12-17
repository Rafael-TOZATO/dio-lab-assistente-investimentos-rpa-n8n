import unittest
from scripts.pipeline import post_webhook

class WebhookSecurityTests(unittest.TestCase):
    def test_external_http_is_rejected(self):
        with self.assertRaises(ValueError):
            post_webhook("http://example.com/webhook", {"x": 1}, retries=0)

    def test_localhost_http_is_allowed(self):
        from unittest.mock import Mock, patch
        response = Mock(status_code=200, text="ok")
        response.raise_for_status.return_value = None
        with patch("scripts.pipeline.requests.post", return_value=response):
            self.assertEqual(post_webhook("http://localhost:5678/webhook", {"x": 1}, retries=0).status_code, 200)

if __name__ == "__main__":
    unittest.main()
