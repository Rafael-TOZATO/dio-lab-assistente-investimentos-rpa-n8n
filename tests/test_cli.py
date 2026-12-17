import os, subprocess, sys, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class CliConfigurationTests(unittest.TestCase):
    def test_external_source_must_be_explicit(self):
        env = os.environ.copy()
        env.pop('SOURCE_URL', None)
        env.pop('N8N_WEBHOOK_URL', None)
        result = subprocess.run([sys.executable, 'scripts/run_pipeline.py'], cwd=ROOT, env=env, capture_output=True, text=True)
        self.assertEqual(result.returncode, 2)
        self.assertIn('Defina SOURCE_URL/--source', result.stderr)

if __name__ == '__main__':
    unittest.main()
