The OpenRouter Models API provides programmatic access to metadata, capabilities, context limits, pricing, and provider endpoints for every model available on OpenRouter. The catalog updates continuously as providers deploy new models, adjust pricing, and add hardware endpoints.

## Catalog endpoints <a id="catalog-endpoints"></a>
OpenRouter provides several endpoints for discovering and inspecting models:

```mermaid
block-beta
columns 4
  h_0["<b>Method</b>"]
  h_1["<b>Endpoint</b>"]
  h_2["<b>Auth</b>"]
  h_3["<b>Purpose</b>"]
  c_0_0["`GET`"]
  c_0_1["`/api/v1/models`"]
  c_0_2["Optional"]
  c_0_3["Public catalog with server-side filtering, sorting, and pagination."]
  c_1_0["`GET`"]
  c_1_1["`/api/v1/models/user`"]
  c_1_2["Required"]
  c_1_3["Catalog filtered to models accessible by your API key, reflecting your workspace guardrails, provider preferences, an..."]
  c_2_0["`GET`"]
  c_2_1["`/api/v1/model/(author)/(slug)`"]
  c_2_2["Optional"]
  c_2_3["Detailed record for a single model, resolving aliases and variants automatically."]
  c_3_0["`GET`"]
  c_3_1["`/api/v1/models/(author)/(slug)/endpoints`"]
  c_3_2["Optional"]
  c_3_3["Per-provider endpoints for a model with quantization, pricing, context limits, and availability."]
  c_4_0["`GET`"]
  c_4_1["`/api/v1/models/count`"]
  c_4_2["Optional"]
  c_4_3["Total count of models matching an `output_modalities` filter."]
  c_5_0["`GET`"]
  c_5_1["`/api/v1/endpoints/zdr`"]
  c_5_2["Optional"]
  c_5_3["Preview of provider endpoints that support Zero Data Retention (ZDR)."]
  c_6_0["`GET`"]
  c_6_1["`/api/v1/images/models`"]
  c_6_2["Optional"]
  c_6_3["Dedicated image generation catalog with typed `input_modalities`, `output_modalities`, and capability descriptors."]
  c_7_0["`GET`"]
  c_7_1["`/api/v1/images/models/(author)/(slug)/endpoints`"]
  c_7_2["Optional"]
  c_7_3["Per-provider endpoints for an image generation model with typed modality members, capabilities, and pricing."]
  c_8_0["`GET`"]
  c_8_1["`/api/v1/videos/models`"]
  c_8_2["Optional"]
  c_8_3["Dedicated video generation catalog with duration, resolution, SKU pricing, and typed `input_modalities` and `output_m..."]
  c_9_0["`GET`"]
  c_9_1["`/api/v1/embeddings/models`"]
  c_9_2["Optional"]
  c_9_3["Dedicated text and multimodal embedding catalog with typed `input_modalities` and `output_modalities`."]
  c_10_0["`GET`"]
  c_10_1["`/api/v1/rerank/models`"]
  c_10_2["Optional"]
  c_10_3["Dedicated rerank catalog with typed `input_modalities`, `output_modalities`, and input-token or search-unit pricing."]
  c_11_0["`GET`"]
  c_11_1["`/api/v1/audio/speech/models`"]
  c_11_2["Optional"]
  c_11_3["Dedicated text-to-speech catalog with voices, output formats, and speed ranges."]
  c_12_0["`GET`"]
  c_12_1["`/api/v1/audio/speech/models/(author)/(slug)`"]
  c_12_2["Optional"]
  c_12_3["Single text-to-speech model with per-endpoint voices and speech parameters."]
  c_13_0["`GET`"]
  c_13_1["`/api/v1/audio/transcriptions/models`"]
  c_13_2["Optional"]
  c_13_3["Dedicated speech-to-text catalog with typed `input_modalities`, `output_modalities`, and per-endpoint transcription p..."]
  c_14_0["`GET`"]
  c_14_1["`/api/v1/audio/transcriptions/models/(author)/(slug)`"]
  c_14_2["Optional"]
  c_14_3["Single speech-to-text model with per-endpoint transcription parameters (`response_format`, `timestamp_granularities`,..."]
```text

| Method | Endpoint | Auth | Purpose |
|---|---|---|---|
| `GET` | `/api/v1/models` | Optional | Public catalog with server-side filtering, sorting, and pagination. |
| `GET` | `/api/v1/models/user` | Required | Catalog filtered to models accessible by your API key, reflecting your workspace guardrails, provider preferences, and privacy settings. |
| `GET` | `/api/v1/model/{author}/{slug}` | Optional | Detailed record for a single model, resolving aliases and variants automatically. |
| `GET` | `/api/v1/models/{author}/{slug}/endpoints` | Optional | Per-provider endpoints for a model with quantization, pricing, context limits, and availability. |
| `GET` | `/api/v1/models/count` | Optional | Total count of models matching an `output_modalities` filter. |
| `GET` | `/api/v1/endpoints/zdr` | Optional | Preview of provider endpoints that support Zero Data Retention (ZDR). |
| `GET` | `/api/v1/images/models` | Optional | Dedicated image generation catalog with typed `input_modalities`, `output_modalities`, and capability descriptors. |
| `GET` | `/api/v1/images/models/{author}/{slug}/endpoints` | Optional | Per-provider endpoints for an image generation model with typed modality members, capabilities, and pricing. |
| `GET` | `/api/v1/videos/models` | Optional | Dedicated video generation catalog with duration, resolution, SKU pricing, and typed `input_modalities` and `output_modalities`. |
| `GET` | `/api/v1/embeddings/models` | Optional | Dedicated text and multimodal embedding catalog with typed `input_modalities` and `output_modalities`. |
| `GET` | `/api/v1/rerank/models` | Optional | Dedicated rerank catalog with typed `input_modalities`, `output_modalities`, and input-token or search-unit pricing. |
| `GET` | `/api/v1/audio/speech/models` | Optional | Dedicated text-to-speech catalog with voices, output formats, and speed ranges. |
| `GET` | `/api/v1/audio/speech/models/{author}/{slug}` | Optional | Single text-to-speech model with per-endpoint voices and speech parameters. |
| `GET` | `/api/v1/audio/transcriptions/models` | Optional | Dedicated speech-to-text catalog with typed `input_modalities`, `output_modalities`, and per-endpoint transcription parameters. |
| `GET` | `/api/v1/audio/transcriptions/models/{author}/{slug}` | Optional | Single speech-to-text model with per-endpoint transcription parameters (`response_format`, `timestamp_granularities`, `diarize`, `keyterms`). |


## Query parameters (`` GET /api/v1/models ``) <a id="query-parameters-get-/api/v1/models"></a>
The primary catalog endpoint accepts the following query parameters:

```mermaid
block-beta
columns 4
  h_0["<b>Parameter</b>"]
  h_1["<b>Type</b>"]
  h_2["<b>Default</b>"]
  h_3["<b>Description</b>"]
  c_0_0["`output_modalities`"]
  c_0_1["string"]
  c_0_2["`text`"]
  c_0_3["Comma-separated output modalities to return, or `all`. Options: `text`, `image`, `video`, `speech`, `transcription`, ..."]
  c_1_0["`input_modalities`"]
  c_1_1["string"]
  c_1_2["(all)"]
  c_1_3["Comma-separated input modalities required: `text`, `image`, `audio`, `file`."]
  c_2_0["`endpoints`"]
  c_2_1["string"]
  c_2_2["(all)"]
  c_2_3["Comma-separated API paths the model must serve. Examples: `/api/v1/chat/completions`, `/api/v1/audio/speech`, `/api/a..."]
  c_3_0["`supported_parameters`"]
  c_3_1["string"]
  c_3_2["(all)"]
  c_3_3["Comma-separated API parameters required (e.g. `tools`, `structured_outputs`, `reasoning`)."]
  c_4_0["`sort`"]
  c_4_1["string"]
  c_4_2["(default)"]
  c_4_3["Server-side ordering: `pricing-low-to-high`, `pricing-high-to-low`, `latency-low-to-high`, `throughput-high-to-low`, ..."]
  c_5_0["`min_price`"]
  c_5_1["number"]
  c_5_2["(none)"]
  c_5_3["Minimum prompt price in /Mtokens.Usefulforexcluding‘/M tokens. Useful for excluding \`/Mtokens.Usefulforexcluding‘0``..."]
  c_6_0["`max_price`"]
  c_6_1["number"]
  c_6_2["(none)"]
  c_6_3["Maximum prompt price in $/M tokens."]
  c_7_0["`context`"]
  c_7_1["integer"]
  c_7_2["(none)"]
  c_7_3["Minimum context window size in tokens."]
  c_8_0["`zdr`"]
  c_8_1["string (`true`)"]
  c_8_2["(none)"]
  c_8_3["When set to `true`, returns only models with at least one Zero Data Retention (ZDR) endpoint. This filters the catalo..."]
  c_9_0["`region`"]
  c_9_1["string"]
  c_9_2["(none)"]
  c_9_3["Returns only models with at least one endpoint in the given data region (`eu` or `us`). This filters the catalog only..."]
  c_10_0["`q`"]
  c_10_1["string"]
  c_10_2["(none)"]
  c_10_3["Case-insensitive search string matching model name, author, or description."]
  c_11_0["`offset`"]
  c_11_1["integer"]
  c_11_2["`0`"]
  c_11_3["Number of models to skip for pagination."]
  c_12_0["`limit`"]
  c_12_1["integer"]
  c_12_2["(none)"]
  c_12_3["Maximum number of models to return (up to `1000`)."]
```text

| Parameter | Type | Default | Description |
|---|---|---|---|
| `output_modalities` | string | `text` | Comma-separated output modalities to return, or `all`. Options: `text`, `image`, `video`, `speech`, `transcription`, `audio`, `embeddings`, `rerank`, `decisions`, `all`. |
| `input_modalities` | string | (all) | Comma-separated input modalities required: `text`, `image`, `audio`, `file`. |
| `endpoints` | string | (all) | Comma-separated API paths the model must serve. Examples: `/api/v1/chat/completions`, `/api/v1/audio/speech`, `/api/alpha/extractions`. |
| `supported_parameters` | string | (all) | Comma-separated API parameters required (e.g. `tools`, `structured_outputs`, `reasoning`). |
| `sort` | string | (default) | Server-side ordering: `pricing-low-to-high`, `pricing-high-to-low`, `latency-low-to-high`, `throughput-high-to-low`, `context-high-to-low`, `newest`, `most-popular`. |
| `min_price` | number | (none) | Minimum prompt price in /Mtokens.Usefulforexcluding‘/M tokens. Useful for excluding \`/Mtokens.Usefulforexcluding‘0`` free models or ``-1\` dynamic routers. |
| `max_price` | number | (none) | Maximum prompt price in $/M tokens. |
| `context` | integer | (none) | Minimum context window size in tokens. |
| `zdr` | string (`true`) | (none) | When set to `true`, returns only models with at least one Zero Data Retention (ZDR) endpoint. This filters the catalog only; it doesn’t restrict routing, so other endpoints of the same model may still retain prompts. To enforce ZDR on a request, set `` provider.zdr: true ``; see [Zero Data Retention](/docs/guides/features/zdr). |
| `region` | string | (none) | Returns only models with at least one endpoint in the given data region (`eu` or `us`). This filters the catalog only; it doesn’t restrict routing, so a matched model can still be served by an endpoint outside the region. To keep inference in a region, send requests to the regional base URL (`https://eu.openrouter.ai` or `https://us.openrouter.ai`) and enforce it with a guardrail’s `allowed_data_regions`; see [In-Region Routing](/docs/guides/features/in-region-routing). Requests served by your own BYOK key go to wherever that deployment runs, so provision BYOK deployments in the same region; see [BYOK with In-Region Routing](/docs/guides/features/in-region-routing#byok-with-in-region-routing). |
| `q` | string | (none) | Case-insensitive search string matching model name, author, or description. |
| `offset` | integer | `0` | Number of models to skip for pagination. |
| `limit` | integer | (none) | Maximum number of models to return (up to `1000`). |


## Modality filtering guide <a id="modality-filtering-guide"></a>
By default, `` GET /api/v1/models `` returns **text-output models only**. If you omit `output_modalities`, image generators, embedding models, dedicated speech models, and decision models are excluded.
Pass `output_modalities=all` to receive the complete multi-modal catalog, or target specific capabilities:

```text
# Summarize each response: model count plus a few sample IDs
summary='{model_count: (.data | length), sample_ids: [.data[:5][].id]}'

# Text generation models only (default)
curl -fsS "https://openrouter.ai/api/v1/models" \
  -H "Authorization: Bearer $OPENROUTER_API_KEY" | jq "$summary"

# Every model across all modalities (image, video, text, speech, etc.)
curl -fsS "https://openrouter.ai/api/v1/models?output_modalities=all" \
  -H "Authorization: Bearer $OPENROUTER_API_KEY" | jq "$summary"

# Image generation models
curl -fsS "https://openrouter.ai/api/v1/models?output_modalities=image" \
  -H "Authorization: Bearer $OPENROUTER_API_KEY" | jq "$summary"

# Dedicated text-to-speech models
curl -fsS "https://openrouter.ai/api/v1/models?output_modalities=speech" \
  -H "Authorization: Bearer $OPENROUTER_API_KEY" | jq "$summary"

# Dedicated speech-to-text models
curl -fsS "https://openrouter.ai/api/v1/models?output_modalities=transcription" \
  -H "Authorization: Bearer $OPENROUTER_API_KEY" | jq "$summary"
```text

```text
const queries = ['', '?output_modalities=all', '?output_modalities=image', '?output_modalities=speech', '?output_modalities=transcription'];

for (const query of queries) {
  const response = await fetch(`https://openrouter.ai/api/v1/models${query}`, {
    headers: { Authorization: `Bearer ${process.env.OPENROUTER_API_KEY}` },
  });
  if (!response.ok) throw new Error(`HTTP ${response.status}: ${await response.text()}`);
  const { data } = await response.json();
  // Summarize each response: model count plus a few sample IDs
  console.log(JSON.stringify({
    model_count: data.length,
    sample_ids: data.slice(0, 5).map((m: { id: string }) => m.id),
  }, null, 2));
}
```text

```text
import json
import os

import requests

headers = {"Authorization": f"Bearer {os.environ['OPENROUTER_API_KEY']}"}

# None = text generation models only (default)
# all = every model across all modalities (image, video, text, speech, etc.)
# image = image generation models
# speech = dedicated text-to-speech models
# transcription = dedicated speech-to-text models
for modality in [None, "all", "image", "speech", "transcription"]:
    params = {"output_modalities": modality} if modality else {}
    response = requests.get(
        "https://openrouter.ai/api/v1/models", headers=headers, params=params
    )
    response.raise_for_status()
    data = response.json()["data"]
    # Summarize each response: model count plus a few sample IDs
    summary = {"model_count": len(data), "sample_ids": [m["id"] for m in data[:5]]}
    print(json.dumps(summary, indent=2))
```text

```text
package main

import (
	"encoding/json"
	"fmt"
	"log"
	"net/http"
	"os"
)

type summary struct {
	ModelCount int      `json:"model_count"`
	SampleIDs  []string `json:"sample_ids"`
}

func main() {
	queries := []string{
		"",                                  // Text generation models only (default)
		"?output_modalities=all",           // Every model across all modalities
		"?output_modalities=image",         // Image generation models
		"?output_modalities=speech",        // Dedicated text-to-speech models
		"?output_modalities=transcription", // Dedicated speech-to-text models
	}

	for _, q := range queries {
		req, _ := http.NewRequest("GET", "https://openrouter.ai/api/v1/models"+q, nil)
		req.Header.Set("Authorization", "Bearer "+os.Getenv("OPENROUTER_API_KEY"))
		resp, err := http.DefaultClient.Do(req)
		if err != nil {
			log.Fatal(err)
		}
		if resp.StatusCode >= 400 {
			log.Fatalf("request failed: %s", resp.Status)
		}

		var body struct {
			Data []struct {
				ID string `json:"id"`
			} `json:"data"`
		}
		err = json.NewDecoder(resp.Body).Decode(&body)
		resp.Body.Close()
		if err != nil {
			log.Fatal(err)
		}

		// Summarize each response: model count plus a few sample IDs
		s := summary{ModelCount: len(body.Data), SampleIDs: []string{}}
		for i := 0; i < len(body.Data) && i < 5; i++ {
			s.SampleIDs = append(s.SampleIDs, body.Data[i].ID)
		}
		out, _ := json.MarshalIndent(s, "", "  ")
		fmt.Println(string(out))
	}
}
```text
Output

```text
{
  "model_count": 518,
  "sample_ids": [
    "near-ai/qwen3.8-27b-cyber",
    "near-ai/deepseek-v4.1-flash-1017-cyber",
    "openai/gpt-6.2-astra-pro",
    "openai/gpt-6.2-astra-pro:batch",
    "openai/gpt-6.2-astra"
  ]
}
{
  "model_count": 774,
  "sample_ids": [
    "near-ai/qwen3.8-27b-cyber",
    "near-ai/deepseek-v4.1-flash-1017-cyber",
    "heygen/heygen-avatar-6-turbo",
    "heygen/heygen-avatar-6",
    "openai/gpt-6.2-astra-pro"
  ]
}
{
  "model_count": 73,
  "sample_ids": [
    "microsoft/mai-image-2.7-flash",
    "microsoft/mai-image-2.7",
    "recraft/recraft-v4.1-flash-v2",
    "tencent/hy-world-2.1-panorama",
    "bytedance-seed/seedream-5-5"
  ]
}
{
  "model_count": 41,
  "sample_ids": [
    "speechify/simba-3.5",
    "assemblyai/assemblyai-tts-1",
    "heygen/heygen-voice-1-turbo",
    "heygen/heygen-voice-1-turbo:free",
    "mistralai/voxtral-mini-tts-3-0"
  ]
}
```text

### Important distinction: `audio` vs `speech` vs `transcription` <a id="important-distinction-audio-vs-speech-vs-transcription"></a>
OpenRouter categorizes audio capabilities into three distinct output modalities:

1. **`speech`**: Dedicated Text-to-Speech (TTS) models that run on the `` POST /api/v1/audio/speech `` endpoint (e.g. `assemblyai/assemblyai-tts-1`, `heygen/heygen-voice-1`). They return raw binary audio files (MP3, WAV, PCM). To list their voices and speech parameters, use `` GET /api/v1/audio/speech/models ``.
2. **`transcription`**: Dedicated Speech-to-Text (STT) models that run on the `` POST /api/v1/audio/transcriptions `` endpoint (e.g. `x-ai/grok-stt-2.0`, `nvidia/nemotron-3.5-transcribe`, `openai/whisper-large-v3`). They accept audio file uploads and return transcribed text. To list their supported transcription parameters, use `` GET /api/v1/audio/transcriptions/models ``.
3. **`audio`**: General conversational multimodal models that process or emit audio chunks via `` POST /api/v1/chat/completions `` or `` POST /api/v1/responses `` (e.g. `openai/gpt-audio`, `openai/gpt-audio-mini`, `google/lyria-3-clip-preview`).

## Sentinel prices and safe cheapest-model sorting <a id="sentinel-prices-and-safe-cheapest-model-sorting"></a>
When building model selectors or cost optimizers, be aware of two sentinel price values in the `pricing` object:

1. **`-1` (Dynamic Router models)**: Routers such as `openrouter/auto`, `openrouter/auto-code`, `openrouter/fusion`, and `typesafe/jev-router` set `` pricing.prompt: "-1" `` and `` pricing.completion: "-1" ``. Because these models dynamically delegate to underlying models at runtime, their final cost depends on the selected downstream provider.
2. **`0` (Free models and variants)**: Models ending in `:free` (e.g. `liquid/lfm-2.5-2.6b:free`) and experimental preview models set prompt and completion pricing to `0`.
For rerank models (`` GET /api/v1/rerank/models `` or `output_modalities=rerank`), paid models publish either `pricing.prompt` (USD per input token) or `pricing.request` (USD per search unit, where larger requests cost a multiple of this rate). Search-unit counting varies by provider (for example, one query over up to 100 documents on Cohere, or estimated 500-token query/document chunks counted in groups of 100 on Amazon Bedrock, where long documents can count as multiple units). A rerank model with `` pricing.prompt: "0" `` and a non-zero `pricing.request` is priced per search unit rather than free.

### The naive sort trap <a id="the-naive-sort-trap"></a>
If client code performs a naive numeric sort (`` models.sort((a, b) => a.pricing.prompt - b.pricing.prompt) ``), dynamic router models with `-1` will sort to the very top, followed by free models with `0`. If your application expects a standard paid LLM with direct provider endpoints, sending requests to `-1` routers or rate-limited `:free` variants will produce unexpected routing behavior.

### Safe server-side query <a id="safe-server-side-query"></a>
To query the cheapest paid production chat models server-side in one call, combine three filters:

- `sort=pricing-low-to-high` (orders from lowest price to highest)
- `min_price=0.000001` (excludes `-1` dynamic routers and `$0` free variants)
- `endpoints=/api/v1/chat/completions` (excludes models that only serve batches, embeddings, or media)

```text
curl -fsS "https://openrouter.ai/api/v1/models?sort=pricing-low-to-high&min_price=0.000001&endpoints=/api/v1/chat/completions"
```text

```text
const response = await fetch('https://openrouter.ai/api/v1/models?sort=pricing-low-to-high&min_price=0.000001&endpoints=/api/v1/chat/completions');
```text

```text
response = requests.get(
    "https://openrouter.ai/api/v1/models",
    params={
        "sort": "pricing-low-to-high",
        "min_price": "0.000001",
        "endpoints": "/api/v1/chat/completions",
    },
)
response.raise_for_status()
```text

```text
resp, err := http.Get("https://openrouter.ai/api/v1/models?sort=pricing-low-to-high&min_price=0.000001&endpoints=/api/v1/chat/completions")
if err != nil {
	log.Fatal(err)
}
defer resp.Body.Close()
if resp.StatusCode >= 400 {
	log.Fatalf("request failed: %s", resp.Status)
}
```text

### TypeScript client-side filtering example <a id="typescript-client-side-filtering-example"></a>

```text
interface OpenRouterModel {
  id: string;
  name: string;
  pricing: {
    prompt: string;
    completion: string;
  };
  endpoints?: string[];
}

async function getCheapestStableChatModel(): Promise<OpenRouterModel> {
  const res = await fetch(
    'https://openrouter.ai/api/v1/models?sort=pricing-low-to-high&min_price=0.000001&endpoints=/api/v1/chat/completions',
  );
  if (!res.ok) {
    throw new Error(`Failed to fetch models: ${res.status}`);
  }

  const { data } = (await res.json()) as { data: OpenRouterModel[] };

  // Filter out rolling aliases (~ prefix) and non-standard variants if a pinned model is required
  const stableModels = data.filter((m) => {
    const isPaid = Number(m.pricing.prompt) > 0 && Number(m.pricing.completion) >= 0;
    const isNotFreeVariant = !m.id.endsWith(':free');
    const isNotBatchVariant = !m.id.endsWith(':batch');
    const isNotAlias = !m.id.startsWith('~');
    return isPaid && isNotFreeVariant && isNotBatchVariant && isNotAlias;
  });

  if (stableModels.length === 0) {
    throw new Error('No models matched the selection criteria');
  }

  return stableModels[0];
}

const model = await getCheapestStableChatModel();
console.log(JSON.stringify({ id: model.id, name: model.name, pricing: model.pricing }, null, 2));
```text

```text
import json

import requests

def get_cheapest_stable_chat_model() -> dict:
    res = requests.get(
        "https://openrouter.ai/api/v1/models",
        params={
            "sort": "pricing-low-to-high",
            "min_price": "0.000001",
            "endpoints": "/api/v1/chat/completions",
        },
    )
    if not res.ok:
        raise RuntimeError(f"Failed to fetch models: {res.status_code}")

    data = res.json()["data"]

    # Filter out rolling aliases (~ prefix) and non-standard variants if a pinned model is required
    stable_models = [
        m
        for m in data
        if float(m["pricing"]["prompt"]) > 0
        and float(m["pricing"]["completion"]) >= 0
        and not m["id"].endswith(":free")
        and not m["id"].endswith(":batch")
        and not m["id"].startswith("~")
    ]

    if not stable_models:
        raise RuntimeError("No models matched the selection criteria")

    return stable_models[0]

model = get_cheapest_stable_chat_model()
print(json.dumps({"id": model["id"], "name": model["name"], "pricing": model["pricing"]}, indent=2))
```text

```text
package main

import (
	"encoding/json"
	"errors"
	"fmt"
	"log"
	"net/http"
	"strconv"
	"strings"
)

type OpenRouterModel struct {
	ID      string `json:"id"`
	Name    string `json:"name"`
	Pricing struct {
		Prompt     string `json:"prompt"`
		Completion string `json:"completion"`
	} `json:"pricing"`
	Endpoints []string `json:"endpoints,omitempty"`
}

func getCheapestStableChatModel() (*OpenRouterModel, error) {
	resp, err := http.Get("https://openrouter.ai/api/v1/models?sort=pricing-low-to-high&min_price=0.000001&endpoints=/api/v1/chat/completions")
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()
	if resp.StatusCode >= 400 {
		return nil, fmt.Errorf("failed to fetch models: %d", resp.StatusCode)
	}

	var body struct {
		Data []OpenRouterModel `json:"data"`
	}
	if err := json.NewDecoder(resp.Body).Decode(&body); err != nil {
		return nil, err
	}

	// Filter out rolling aliases (~ prefix) and non-standard variants if a pinned model is required
	for _, m := range body.Data {
		prompt, _ := strconv.ParseFloat(m.Pricing.Prompt, 64)
		completion, _ := strconv.ParseFloat(m.Pricing.Completion, 64)
		isPaid := prompt > 0 && completion >= 0
		isNotFreeVariant := !strings.HasSuffix(m.ID, ":free")
		isNotBatchVariant := !strings.HasSuffix(m.ID, ":batch")
		isNotAlias := !strings.HasPrefix(m.ID, "~")
		if isPaid && isNotFreeVariant && isNotBatchVariant && isNotAlias {
			return &m, nil
		}
	}

	return nil, errors.New("no models matched the selection criteria")
}

func main() {
	model, err := getCheapestStableChatModel()
	if err != nil {
		log.Fatal(err)
	}
	out, _ := json.MarshalIndent(model, "", "  ")
	fmt.Println(string(out))
}
```text

```text
get_cheapest_stable_chat_model() {
  curl -fsS "https://openrouter.ai/api/v1/models?sort=pricing-low-to-high&min_price=0.000001&endpoints=/api/v1/chat/completions" |
    # Filter out rolling aliases (~ prefix) and non-standard variants if a pinned model is required
    jq -e '[.data[] | select(
        (.pricing.prompt | tonumber) > 0 and (.pricing.completion | tonumber) >= 0
        and (.id | endswith(":free") | not)
        and (.id | endswith(":batch") | not)
        and (.id | startswith("~") | not)
      )]
      | if length == 0 then error("No models matched the selection criteria") else .[0] end'
}

get_cheapest_stable_chat_model | jq '{id, name, pricing}'
```text
Output

```text
{
  "id": "inclusionai/ling-3.0-tiny",
  "name": "inclusionAI: Ling 3.0 Tiny",
  "pricing": {
    "prompt": "0.000000015",
    "completion": "0.000000045",
    "input_cache_read": "0.000000003"
  }
}
```text

## Model identifiers, aliases, and variants <a id="model-identifiers-aliases-and-variants"></a>
Model identifiers follow structured naming conventions (see [Model Variants](/docs/guides/routing/model-variants/overview) for details):

### 1. Canonical slugs vs. display IDs <a id="1-canonical-slugs-vs-display-ids"></a>
Every model record contains both an `id` and a `canonical_slug`:

- `id`: The routable slug used in API requests (e.g. `anthropic/claude-3.5-sonnet`).
- `canonical_slug`: The permanent canonical reference for the underlying model checkpoint (e.g. `anthropic/claude-3-5-sonnet-20241022`).
OpenRouter automatically resolves known aliases. If you request `anthropic/claude-3-5-sonnet`, OpenRouter routes it to `anthropic/claude-3.5-sonnet`.

### 2. Rolling aliases (`~` prefix) <a id="2-rolling-aliases-prefix"></a>
Aliases prefixed with `~` (e.g. `~deepseek/deepseek-pro-latest`, `~typesafe/jev-latest`) point dynamically to the latest approved stable version of a model family. Use rolling aliases when you want automatic updates, or use pinned version slugs when reproducibility is critical. See [Latest Resolution](/docs/guides/features/latest-resolution) for details.

### 3. Catalog variants vs. routing suffixes <a id="3-catalog-variants-vs-routing-suffixes"></a>
OpenRouter distinguishes between catalog variants and request-time routing suffixes:

- **Catalog variants** appear as separate entries in `` GET /api/v1/models ``. They include:

  - `:free`: Free rate-limited endpoints provided for testing and evaluation.
  - `:batch`: Discounted asynchronous batch processing endpoints.
  - `:thinking` (deprecated): Reasoning enabled by default on models that previously shipped separate reasoning endpoints (use the `reasoning` parameter instead).
  - `:extended` (deprecated): Larger context window on models that previously offered one.
- **Routing suffixes** do not appear as separate catalog entries. They are modifier flags appended to model IDs at request time on `` POST /api/v1/chat/completions ``:

  - `:nitro`: Prioritizes the lowest latency providers.
  - `:floor`: Selects the cheapest available provider for the model.
  - `:exacto`: Sorts providers by quality signals tuned for tool-calling reliability (mapped to `ProviderSort.Exacto`). See [Exacto](/docs/guides/routing/model-variants/exacto).
  - `:online` (deprecated): Attaches web search results (use the `openrouter:web_search` server tool instead).

## Inspecting provider endpoints <a id="inspecting-provider-endpoints"></a>
A single model (such as `meta-llama/llama-3.3-70b-instruct`) is frequently hosted across dozens of backend providers (Together, Groq, Fireworks, DeepInfra, Lepton, etc.). To inspect the live providers, pricing, quantizations, and status for a model:

```text
curl -fsS "https://openrouter.ai/api/v1/models/meta-llama/llama-3.3-70b-instruct/endpoints"
```text

```text
const res = await fetch(
  'https://openrouter.ai/api/v1/models/meta-llama/llama-3.3-70b-instruct/endpoints',
);
if (!res.ok) {
  throw new Error(`Failed to fetch endpoints: ${res.status}`);
}

const { data } = await res.json();
```text

```text
res = requests.get("https://openrouter.ai/api/v1/models/meta-llama/llama-3.3-70b-instruct/endpoints")
res.raise_for_status()
endpoints = res.json()
```text

```text
resp, err := http.Get("https://openrouter.ai/api/v1/models/meta-llama/llama-3.3-70b-instruct/endpoints")
if err != nil {
	log.Fatal(err)
}
defer resp.Body.Close()
if resp.StatusCode >= 400 {
	log.Fatalf("request failed: %d", resp.StatusCode)
}
body, err := io.ReadAll(resp.Body)
if err != nil {
	log.Fatal(err)
}
fmt.Println(string(body))
```text
The response nests the model record and endpoint records under the top-level `data` envelope:

```text
{
  "data": {
    "id": "meta-llama/llama-3.3-70b-instruct",
    "name": "Meta: Llama 3.3 70B Instruct",
    "endpoints": [
      {
        "provider_name": "DeepInfra",
        "tag": "deepinfra/turbo",
        "context_length": 131072,
        "pricing": {
          "prompt": "0.0000001",
          "completion": "0.00000032"
        },
        "quantization": "fp8",
        "status": 0,
        "uptime_last_30m": 100,
        "supported_parameters": [
          "tools",
          "tool_choice",
          "structured_outputs",
          "response_format"
        ]
      }
    ]
  }
}
```text
Use endpoint metadata when you want to pin requests to specific providers or enforce quantization standards using the `provider` request parameter in Chat Completions.
