# TravelEx Insights

A Flask travel planner that uses the checked-in destination catalog to suggest
places, food and hotels and estimate a daily budget.

From the repository root, install the dependencies and start the application:

```sh
python -m pip install -r travelex-insights/requirements.txt
python app.py
```

The development server defaults to http://127.0.0.1:5001.

The root module also exposes the Flask application to Flask CLI and WSGI
servers as `app:app`. For example:

```sh
python -m flask --app app routes
python -m flask --app app run --port 5001
```

Run the regression tests:

```sh
python -m unittest -v test_app_entrypoint
```
