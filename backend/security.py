
import time
from collections import defaultdict
from threading import Lock


class InMemoryRateLimiter:

    def __init__(
        self,
        limit: int,
        window_seconds: int,
    ):

        self.limit = limit

        self.window_seconds = (
            window_seconds
        )

        self._requests = (
            defaultdict(list)
        )

        self._lock = Lock()


    def allow(
        self,
        client_key: str,
    ) -> bool:

        now = time.time()

        with self._lock:

            timestamps = (
                self._requests[
                    client_key
                ]
            )


            cutoff = (
                now
                -
                self.window_seconds
            )


            timestamps[:] = [

                timestamp

                for timestamp
                in timestamps

                if timestamp > cutoff

            ]


            if (
                len(timestamps)
                >=
                self.limit
            ):

                return False


            timestamps.append(
                now
            )


            return True


    def reset(self):

        with self._lock:

            self._requests.clear()
