import json, unittest
from pathlib import Path
from unittest.mock import Mock, patch
from scripts.pipeline import extract_customers, build_payload, parse_brl, post_webhook

HTML=(Path(__file__).parents[1]/"docs"/"index.html").read_text(encoding="utf-8")

class PipelineTests(unittest.TestCase):
    def test_extracts_and_normalizes_demo_html(self):
        clients=extract_customers(HTML)
        self.assertEqual(len(clients),10)
        self.assertEqual(clients[0]["saldo_brl"],"12500.00")
        self.assertEqual(clients[0]["perfil"],"conservador")
    def test_payload_schema(self):
        payload=build_payload(extract_customers(HTML),"fixture")
        self.assertEqual(payload["schema_version"],"1.0")
        self.assertEqual(len(payload["customers"]),10)
    def test_rejects_empty_or_invalid_table(self):
        with self.assertRaises(ValueError): extract_customers("<html></html>")
    def test_brl_parser(self):
        self.assertEqual(parse_brl("R$ 1.234,56"),"1234.56")
        with self.assertRaises(ValueError): parse_brl("-R$ 1,00")
    @patch("scripts.pipeline.requests.post")
    def test_webhook_delivery_and_idempotency(self, post):
        response=Mock(status_code=200,text='ok'); response.raise_for_status.return_value=None
        post.return_value=response
        payload={"schema_version":"1.0","customers":[{"id":"demo"}]}
        result=post_webhook("https://n8n.example/webhook/customers",payload,retries=0)
        self.assertEqual(result.status_code,200)
        kwargs=post.call_args.kwargs
        self.assertIn("Idempotency-Key",kwargs["headers"])
        self.assertEqual(kwargs["json"],payload)
    @patch("scripts.pipeline.requests.post")
    def test_retries_transient_http_error(self,post):
        import requests
        good=Mock(status_code=200,text="ok"); good.raise_for_status.return_value=None
        post.side_effect=[requests.Timeout("timeout"),good]
        with patch("scripts.pipeline.time.sleep"):
            self.assertEqual(post_webhook("https://n8n.example/webhook/x",{"x":1},retries=1).status_code,200)
        self.assertEqual(post.call_count,2)

if __name__=="__main__": unittest.main()
