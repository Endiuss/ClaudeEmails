"""python -m dashboard [--port 8765]  ->  http://127.0.0.1:8765"""
import argparse
import sys

from .server import serve

DEFAULT_PORT = 8765


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(prog="dashboard")
    parser.add_argument("--port", type=int, default=DEFAULT_PORT)
    args = parser.parse_args(argv)
    try:
        httpd = serve(args.port)
    except FileNotFoundError as exc:
        sys.stderr.write(f"Nothing to show yet ({exc.filename}). Run the pipeline first: python run.py\n")
        return 1
    sys.stdout.write(f"Dashboard: http://127.0.0.1:{args.port}  (Ctrl+C to stop)\n")
    sys.stdout.flush()
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        httpd.server_close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
