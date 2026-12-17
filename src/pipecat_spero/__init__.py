# Copyright (c) 2026, PatientDesk AI / Spero
# SPDX-License-Identifier: BSD-2-Clause

"""Pipecat STT and TTS services for Spero Audio (Odesa-1 & Spero TTS)."""

from pipecat_spero.stt import (
    SPERO_STT_SAMPLE_RATE,
    SperoHttpSTTService,
    SperoHttpSTTSettings,
    SperoSTTService,
    SperoSTTSettings,
    language_to_spero_language,
)
from pipecat_spero.tts import (
    DEFAULT_MODEL,
    DEFAULT_VOICE,
    MAX_STREAM_CHARS,
    SPERO_FILE_SAMPLE_RATES,
    SPERO_TTS_SAMPLE_RATE,
    SPERO_VOICES,
    SperoHttpTTSService,
    SperoTTSService,
    SperoTTSSettings,
)

__all__ = [
    "DEFAULT_MODEL",
    "DEFAULT_VOICE",
    "MAX_STREAM_CHARS",
    "SPERO_FILE_SAMPLE_RATES",
    "SPERO_STT_SAMPLE_RATE",
    "SPERO_TTS_SAMPLE_RATE",
    "SPERO_VOICES",
    "SperoHttpSTTService",
    "SperoHttpSTTSettings",
    "SperoHttpTTSService",
    "SperoSTTService",
    "SperoSTTSettings",
    "SperoTTSService",
    "SperoTTSSettings",
    "language_to_spero_language",
]
