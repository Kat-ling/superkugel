"""Erinnerungen, Radio und Rätsel macht Alexa selbst besser (in 1.3 aus der Superkugel entfernt).
Podcasts ebenso, solange keine Lieblingssendung und kein Suchschlüssel eingerichtet sind (1.7.2).

Kurzer Hinweis, wie es mit Alexa geht – dann endet die Sitzung, damit sie es gleich direkt zu Alexa sagen kann.
Die KI wird dafür nicht gefragt: sie könnte sonst versprechen, eine Erinnerung angelegt zu haben.
"""

from __future__ import annotations

import re

from ask_sdk_core.handler_input import HandlerInput
from ask_sdk_model import Response

from superkugel.handlers.common import Services, end_with
from superkugel.language import plain

# „Spiel Ö3“ landet meist beim Hörbuch-Intent; nur ganze Wörter („Radiokrimi“ ist kein Radio)
_RADIO = re.compile(r"\b(radio|radiosender|sender|oe ?(1|3|eins|drei)|fm ?(4|vier)|kronehit|antenne)\b")


# Nur eindeutige Wörter: „Sendung“ kann auch Fernsehen oder ein Paket sein
_PODCAST = re.compile(r"\b(podcast\w*|\w*mediathek\w*|\w*audiothek\w*)\b")


def is_radio(raw: str) -> bool:
    return bool(_RADIO.search(plain(raw)))


def is_podcast(raw: str) -> bool:
    return bool(_PODCAST.search(plain(raw)))


def podcasts_ready(services: Services) -> bool:
    """Lieblingssendungen oder Mediensuche eingerichtet? Dann übernimmt die Superkugel Podcasts selbst."""
    from superkugel.audiobooks import media

    try:
        if media.list_shows(services.store):
            return True
    except Exception:  # noqa: BLE001 - im Zweifel lieber auf Alexa verweisen
        return False
    return bool(services.params.podcast_index_credentials())


def _hint(services: Services, hi: HandlerInput, key: str) -> Response:
    services.count("alexa_hint")
    return end_with(services, hi, services.t(key))


def reminder(services: Services, hi: HandlerInput) -> Response:
    return _hint(services, hi, "hint_reminder")


def radio(services: Services, hi: HandlerInput) -> Response:
    return _hint(services, hi, "hint_radio")


def podcast(services: Services, hi: HandlerInput) -> Response:
    return _hint(services, hi, "hint_podcast")


def quiz(services: Services, hi: HandlerInput) -> Response:
    return _hint(services, hi, "hint_quiz")
