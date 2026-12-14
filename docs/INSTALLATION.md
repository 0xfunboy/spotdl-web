# Local installation

Run these commands from the repository root with Python 3.11 or later.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python app.py
```

Open [the local preview](http://127.0.0.1:5000/). Choose **Library**, select
an album and then search for `Song 2.1` under **Search**. The browser only
searches the built-in sample tracks. Stop Flask with Ctrl+C.

Use `.venv/bin/python -m unittest` to check the local view without a running server.
