
import time
from pypresence import Presence


CLIENT_ID = "1582227249334190104"
RECONNECT_INTERVAL = 10


class DiscordPresence:

    def __init__(self):
        self.rpc = None
        self.last_document = None
        self.last_attempt = 0

    def disconnect(self):

        if self.rpc:
            try:
                self.rpc.clear()
            except Exception:
                pass

            try:
                self.rpc.close()
            except Exception:
                pass

        self.rpc = None
        self.last_document = None

    def connect(self):

        try:
            rpc = Presence(CLIENT_ID)
            rpc.connect()

            self.rpc = rpc

            print("Connected to Discord Rich Presence!")
            return True

        except Exception as e:
            print("Discord connection unavailable:", e)
            self.rpc = None
            return False

    def update(self, document):

        if not document:

            if self.rpc and self.last_document:
                try:
                    self.rpc.clear()
                    print("Discord presence cleared.")

                except Exception as e:
                    print("Discord clear failed:", e)
                    self.disconnect()

            self.last_document = None
            return

        filename = document["filename"]

        if filename == self.last_document:
            return

        if self.rpc is None:

            if time.monotonic() - self.last_attempt < RECONNECT_INTERVAL:
                return

            self.last_attempt = time.monotonic()

            if not self.connect():
                return

        try:
            self.rpc.update(
                state=filename[:128]
            )

            self.last_document = filename

            print(f"Discord updated: {filename}")

        except Exception as e:

            print("Discord update failed:", e)

            self.disconnect()

            # The next monitoring cycle will retry
            # after the reconnect interval.

    def close(self):

        self.disconnect()
