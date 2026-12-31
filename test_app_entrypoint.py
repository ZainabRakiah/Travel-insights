"""Regression coverage for the root application entry point."""
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent


class EntrypointTests(unittest.TestCase):
    def test_flask_cli_can_discover_routes(self):
        result = subprocess.run(
            [sys.executable, "-m", "flask", "--app", "app", "routes"],
            cwd=ROOT, capture_output=True, text=True, timeout=15,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("/plan", result.stdout)

    def test_wsgi_import_serves_templates_and_static_files(self):
        from app import app

        with app.test_client() as client:
            self.assertEqual(client.get("/").status_code, 200)
            with client.get("/static/script.js") as script:
                self.assertEqual(script.status_code, 200)
            response = client.post(
                "/plan", data={"destination": "goa", "budget": "12000", "days": "3"}
            )
            self.assertEqual(response.status_code, 200)
            self.assertIn(b"Trip plan for Goa", response.data)
            self.assertIn(b"4,000", response.data)

    def test_invalid_budget_shows_validation_error(self):
        from app import app

        with app.test_client() as client:
            response = client.post(
                "/plan", data={"destination": "Goa", "budget": "-1", "days": "3"}
            )
            self.assertEqual(response.status_code, 200)
            self.assertIn(b"Budget cannot be negative.", response.data)


if __name__ == "__main__":
    unittest.main()
