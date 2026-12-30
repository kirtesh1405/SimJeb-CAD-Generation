"""Local SimJEB Dash server. Run python app.py or StartExplorer.cmd."""
import argparse
import http.client
import json
import socket
import threading
import webbrowser
from contextlib import closing

from dash import Dash
from werkzeug.serving import make_server
from layout import layout
from callbacks import register_callbacks

app = Dash(__name__, title="SimJEB | Bracket shape explorer", update_title=None,
           assets_ignore=r"explorer\.js$")
app.layout = layout
register_callbacks(app)

HOST = "127.0.0.1"


def run(open_browser=True):
    try:
        server = make_server(HOST, 8058, app.server, threaded=True)
    except SystemExit as exc:
        raise SystemExit("Cannot bind port 8058. Check for an existing SimJEB window.") from exc
    port = server.server_port
    url = f"http://{HOST}:{port}/"
    worker = threading.Thread(target=server.serve_forever, daemon=True)
    worker.start()
    try:
        with closing(http.client.HTTPConnection(HOST, port, timeout=8)) as client:
            client.request("GET", "/_dash-layout")
            response = client.getresponse()
            if response.status != 200 or json.loads(response.read()).get("type") != "Main":
                raise RuntimeError("The SimJEB Dash layout did not load.")
        print(f"SimJEB ready at {url}", flush=True)
        print("Keep this window open. Press Ctrl+C to stop.", flush=True)
        if open_browser:
            webbrowser.open(url)
        while worker.is_alive():
            worker.join(.5)
    except KeyboardInterrupt:
        print("Stopping SimJEB.")
    except (socket.timeout, OSError) as exc:
        raise RuntimeError("Local connection failed. Run StartExplorer.cmd from Windows Command Prompt.") from exc
    finally:
        server.shutdown()
        server.server_close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--no-browser", action="store_true")
    run(not parser.parse_args().no_browser)
