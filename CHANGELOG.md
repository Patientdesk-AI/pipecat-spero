# Changelog

All notable changes to `pipecat-spero` will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2026-12-17

### Added

- `SperoSTTService`: Live WebSocket speech-to-text service (`wss://api.spero.audio/v1/audio/stream`) supporting `odesa-1-pro`, `odesa-1-fast`, and `odesa-1-mini`, 36 ISO languages plus `"auto"`, `smart_format`, `transcription_mode`, server VAD tuning, and classified WebSocket close code handling.
- `SperoHttpSTTService`: Segmented REST speech-to-text service (`POST /v1/audio/transcriptions`) with optional Server-Sent Events streaming (`stream=True`).
- `SperoHttpTTSService` (with `SperoTTSService` alias): Streaming and non-streaming HTTP text-to-speech service (`POST /v1/audio/speech`) for `spero-v1` with public voices `spero-f1` and `spero-m1`, automatic 600-character / single-paragraph chunking in stream mode, and strict PCM16/WAV format validation.
- Optional `zero_data_retention=True` (`X-Data-Retention: zero` header) across all STT and TTS services.
- Standalone voice agent example (`examples/voice_spero.py`) and comprehensive unit test suite.
