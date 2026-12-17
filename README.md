# pipecat-spero

[Pipecat](https://github.com/pipecat-ai/pipecat) Speech-to-Text (STT) and Text-to-Speech (TTS) services for [Spero Audio](https://spero.audio).

- **Spero STT (`Odesa-1`)**: Low-latency streaming WebSocket (`SperoSTTService`) and segmented REST (`SperoHttpSTTService`) speech-to-text supporting `odesa-1-pro`, `odesa-1-fast`, and `odesa-1-mini` across 36 languages plus automatic language detection (`"auto"`).
- **Spero TTS (`spero-v1`)**: OpenAI-compatible streaming HTTP text-to-speech (`SperoHttpTTSService`) with ~330 ms TTFB, 24 kHz mono PCM16 output, automatic paragraph/600-character chunking, and public voices `spero-f1` (female, US English, default) and `spero-m1` (male, US English).
- **Zero Data Retention (ZDR)**: Optional `zero_data_retention=True` sends `X-Data-Retention: zero` on all HTTP and WebSocket upgrade requests so audio and transcripts are never stored.
- **Transparent Pricing**: Pay-as-you-go usage pricing — see [spero.audio](https://spero.audio) for current rates and free developer credits.

## Installation

Using `uv` (recommended):

```bash
uv add pipecat-spero
```

Or with `pip`:

```bash
pip install pipecat-spero
```

## Prerequisites

1. Create a Spero account and API key at [spero.audio](https://spero.audio).
2. Set the `SPERO_API_KEY` environment variable:

```bash
export SPERO_API_KEY="your-spero-api-key"
```

## Usage with Pipecat Pipeline

```python
import os
import aiohttp

from pipecat.pipeline.pipeline import Pipeline
from pipecat.services.openai.llm import OpenAILLMService
from pipecat_spero import SperoHttpTTSService, SperoSTTService

async with aiohttp.ClientSession() as session:
    stt = SperoSTTService(
        api_key=os.environ["SPERO_API_KEY"],
        zero_data_retention=True,
        settings=SperoSTTService.Settings(
            model="odesa-1-pro",
        ),
    )

    tts = SperoHttpTTSService(
        api_key=os.environ["SPERO_API_KEY"],
        aiohttp_session=session,
        zero_data_retention=True,
        settings=SperoHttpTTSService.Settings(
            voice="spero-f1",  # or "spero-m1"
        ),
    )

    llm = OpenAILLMService(api_key=os.environ["OPENAI_API_KEY"])

    pipeline = Pipeline(
        [
            transport.input(),
            stt,
            user_aggregator,
            llm,
            tts,
            transport.output(),
            assistant_aggregator,
        ]
    )
```

> **Note:** `SperoTTSService` is also exported as an alias for `SperoHttpTTSService`. For segmented batch STT over REST (`POST /v1/audio/transcriptions`), import `SperoHttpSTTService`.

## Running the Example

A complete single-file voice agent example is provided at [`examples/voice_spero.py`](examples/voice_spero.py).

1. Install dependencies (including `pipecat-ai[runner,silero,openai]` or your preferred transport extra):

```bash
uv sync --dev
uv pip install "pipecat-ai[runner,silero,openai,webrtc]"
```

2. Set required environment variables:

```bash
export SPERO_API_KEY="your-spero-api-key"
export OPENAI_API_KEY="your-openai-api-key"
# Optional: choose "spero-f1" (default) or "spero-m1"
export SPERO_VOICE_ID="spero-f1"
```

3. Run the bot:

```bash
uv run python examples/voice_spero.py
```

## Version Compatibility

- **Tested with Pipecat >= 1.16.0** (requires `pipecat-ai>=1.16.0` for `send_sample_rate` and `segment_sample_rate` 16 kHz resampling support).
- **Python >= 3.11**.

## Development

```bash
uv sync --dev
uv run pytest -v
uv run ruff check src tests examples
uv run ruff format --check src tests examples
uv run pyright src tests
```

## Maintainer & Attribution

Officially maintained by the Spero / PatientDesk AI team — [https://spero.audio](https://spero.audio).

- Documentation: [https://spero.audio/docs](https://spero.audio/docs)
- Issues & Feedback: [https://github.com/Patientdesk-AI/pipecat-spero/issues](https://github.com/Patientdesk-AI/pipecat-spero/issues)

## License

BSD-2-Clause. See [LICENSE](LICENSE).
