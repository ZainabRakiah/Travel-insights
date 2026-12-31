"""TravelEx Insights: run with `python app.py` or import `app:app`."""
import os
from importlib import import_module

# Both files are named app.py. Load the inner module by its qualified name
# so Flask CLI and WSGI imports never resolve this wrapper as the inner app.
app = import_module("travelex-insights.app").app

if __name__ == "__main__":
    # Default 5001: macOS often reserves 5000 for AirPlay Receiver.
    port = int(os.environ.get("PORT", "5001"))
    app.run(debug=True, port=port)
