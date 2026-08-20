
"""
Simple production-compatible static frontend server.

Usage:

    python frontend/server.py

The API remains a separate FastAPI service.
"""


from http.server import (
    SimpleHTTPRequestHandler,
    ThreadingHTTPServer,
)

from pathlib import Path


ROOT = Path(
    __file__
).resolve().parent


class FrontendHandler(
    SimpleHTTPRequestHandler
):

    def __init__(
        self,
        *args,
        **kwargs
    ):

        super().__init__(
            *args,
            directory=str(ROOT),
            **kwargs
        )


def main():

    server = (
        ThreadingHTTPServer(

            (
                "0.0.0.0",
                8080,
            ),

            FrontendHandler,

        )
    )


    print(
        "Engineering Calculator frontend "
        "running on port 8080"
    )


    try:

        server.serve_forever()

    except KeyboardInterrupt:

        pass

    finally:

        server.server_close()


if __name__ == "__main__":

    main()
