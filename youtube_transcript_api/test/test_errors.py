import copy
import pickle
from unittest import TestCase

from requests import HTTPError

from youtube_transcript_api import (
    NoTranscriptFound,
    RequestBlocked,
    TranscriptList,
    TranscriptsDisabled,
    VideoUnplayable,
    YouTubeRequestFailed,
)
from youtube_transcript_api.proxies import WebshareProxyConfig


class TestErrors(TestCase):
    def test_exceptions_can_be_pickled_and_copied(self):
        exceptions = [
            TranscriptsDisabled("abc"),
            YouTubeRequestFailed("abc", HTTPError("500 Server Error")),
            VideoUnplayable("abc", "reason", ["sub reason"]),
            RequestBlocked("abc").with_proxy_config(
                WebshareProxyConfig(proxy_username="user", proxy_password="password")
            ),
            NoTranscriptFound("abc", ["cz"], TranscriptList("abc", {}, {}, [])),
        ]

        for exception in exceptions:
            for restored in (
                pickle.loads(pickle.dumps(exception)),
                copy.copy(exception),
            ):
                self.assertIs(type(restored), type(exception))
                self.assertEqual(str(restored), str(exception))
                self.assertEqual(restored.video_id, "abc")
