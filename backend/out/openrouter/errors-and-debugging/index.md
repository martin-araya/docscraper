For errors, OpenRouter returns a JSON response with the following shape:

```text
type ErrorResponse = {
  error: {
    code: number;
    message: string;
    metadata?: Record<string, unknown>;
  };
};
```
The HTTP Response will have the same status code as `error.code`, forming a request error if:

- Your original request is invalid
- Your API key/account is out of credits
Otherwise, the returned HTTP response status will be `200` and any error occurred while the LLM is producing the output will be emitted in the response body or as an SSE data event.
Example code for printing errors in JavaScript:

```javascript
const request = await fetch('https://openrouter.ai/api/v1/chat/completions', {
  method: 'POST',
  headers: {
    Authorization: `Bearer ${process.env.OPENROUTER_API_KEY}`,
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({
    model: 'openai/gpt-4o-mini',
    messages: [{ role: 'user', content: 'Hello' }],
  }),
});
console.log(request.status); // An error code unless the model started processing your request
const response = await request.json();

// Errors before processing return a non-200 status; errors during generation
// can still appear in the body of a 200 response, at the top level or on the
// choice next to partial content.
const error = response.error ?? response.choices?.[0]?.error;
if (error) {
  console.error(error.code);
  console.error(error.message);
} else {
  console.log(response.choices[0].message.content);
}
```

```python
import os
import requests

request = requests.post(
    'https://openrouter.ai/api/v1/chat/completions',
    headers={
        'Authorization': f"Bearer {os.environ['OPENROUTER_API_KEY']}",
        'Content-Type': 'application/json',
    },
    json={
        'model': 'openai/gpt-4o-mini',
        'messages': [{'role': 'user', 'content': 'Hello'}],
    },
)
print(request.status_code)  # An error code unless the model started processing your request
response = request.json()

# Errors before processing return a non-200 status; errors during generation
# can still appear in the body of a 200 response, at the top level or on the
# choice next to partial content.
error = response.get('error') or response['choices'][0].get('error')
if error:
    print(error['code'])
    print(error['message'])
else:
    print(response['choices'][0]['message']['content'])
```

```go
package main

import (
	"bytes"
	"encoding/json"
	"fmt"
	"net/http"
	"os"
)

func main() {
	body, _ := json.Marshal(map[string]any{
		"model":    "openai/gpt-4o-mini",
		"messages": []map[string]string{{"role": "user", "content": "Hello"}},
	})
	req, _ := http.NewRequest("POST", "https://openrouter.ai/api/v1/chat/completions", bytes.NewReader(body))
	req.Header.Set("Authorization", "Bearer "+os.Getenv("OPENROUTER_API_KEY"))
	req.Header.Set("Content-Type", "application/json")

	resp, err := http.DefaultClient.Do(req)
	if err != nil {
		panic(err)
	}
	defer resp.Body.Close()
	fmt.Println(resp.StatusCode) // An error code unless the model started processing your request

	type apiError struct {
		Code    int    `json:"code"`
		Message string `json:"message"`
	}
	var response struct {
		Error   *apiError `json:"error"`
		Choices []struct {
			Error   *apiError `json:"error"`
			Message struct {
				Content string `json:"content"`
			} `json:"message"`
		} `json:"choices"`
	}
	if err := json.NewDecoder(resp.Body).Decode(&response); err != nil {
		panic(err)
	}

	// Errors before processing return a non-200 status; errors during generation
	// can still appear in the body of a 200 response, at the top level or on the
	// choice next to partial content.
	apiErr := response.Error
	if apiErr == nil && len(response.Choices) > 0 {
		apiErr = response.Choices[0].Error
	}
	if apiErr != nil {
		fmt.Fprintln(os.Stderr, apiErr.Code)
		fmt.Fprintln(os.Stderr, apiErr.Message)
	} else {
		fmt.Println(response.Choices[0].Message.Content)
	}
}
```

```text
response=$(curl -s -w '\n%{http_code}' https://openrouter.ai/api/v1/chat/completions \
  -H "Authorization: Bearer $OPENROUTER_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "openai/gpt-4o-mini",
    "messages": [{ "role": "user", "content": "Hello" }]
  }')
status=$(tail -n1 <<< "$response")
body=$(sed '$d' <<< "$response")
echo "$status" # An error code unless the model started processing your request

if jq -e '.error // .choices[0].error' <<< "$body" > /dev/null; then
  # Errors before processing return a non-200 status; errors during generation
  # can still appear in the body of a 200 response, at the top level or on the
  # choice next to partial content.
  jq -r '(.error // .choices[0].error) | .code, .message' <<< "$body" >&2
else
  jq -r '.choices[0].message.content' <<< "$body"
fi
```

```text
response=$(curl -s -w '\n%{http_code}' https://openrouter.ai/api/v1/chat/completions \
  -H "Authorization: Bearer $OPENROUTER_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "openai/gpt-4o-mini",
    "messages": [{"role": "user", "content": "Hello"}]
  }')
echo "${response##*$'\n'}" # An error code unless the model started processing your request

# Errors before processing return a non-200 status; errors during generation
# can still appear in the body of a 200 response, at the top level or on the
# choice next to partial content.
echo "${response%$'\n'*}" | jq -r '
  (.error // .choices[0].error) as $e
  | if $e then "\($e.code)\n\($e.message)" else .choices[0].message.content end'
```
Output

```text
200
Hello! How can I assist you today?
```

## Error codes <a id="error-codes"></a>

- **400**: Bad Request (invalid or missing params, CORS)
- **401**: Invalid credentials (OAuth session expired, disabled/invalid API key)
- **402**: Your account or API key has insufficient credits. Add more credits and retry the request.
- **403**: Forbidden (insufficient permissions, guardrail block, or moderation flag)
- **408**: Your request timed out
- **429**: You are being rate limited
- **502**: Your chosen model is down or we received an invalid response from it
- **503**: There is no available model provider that meets your routing requirements
If `` POST /api/v1/chat/completions `` rejects your video-only model, submit a new request to `` POST /api/v1/videos `` without a `messages` array. To generate a video from text, send a top-level `prompt`. To upscale a video, send the source video in `input_references` as shown in the [video upscale request example](/docs/guides/overview/multimodal/video-generation#submitting-a-video-upscale-request). Runway video upscale requires one `video_url` entry and rejects `prompt`. The [Video Generation guide](/docs/guides/overview/multimodal/video-generation#submitting-a-video-generation-request) shows how to submit a job, poll for completion, and download the video.
The asynchronous video API has its own statuses for job retrieval, such as `404` before a job completes and `410` after its content expires. See the [Video API error reference](/docs/api_reference/videos#errors).

## Retry-After header <a id="retry-after-header"></a>
On `429` and `503` responses, and on `402` responses whose `error.metadata.limit_source` is `openrouter_in_flight_budget` (see [In-flight spending budget](/docs/api_reference/limits#in-flight-spending-budget)), OpenRouter may include a standard HTTP `Retry-After` response header indicating how many seconds to wait before retrying. A `402` without the header is not a wait-and-retry case; see [Handling 402 errors](/docs/api_reference/limits#handling-402-errors).

```text
HTTP/1.1 429 Too Many Requests
Retry-After: 60
```
The OpenAI SDK, Anthropic SDK, Vercel AI SDK, and OpenRouter SDK already respect this header for backoff on the statuses each SDK retries automatically. None of them retries a `402` on its own, so for the in-flight budget case catch the error, read `Retry-After`, and retry explicitly. If you’re using `fetch` directly, honor it before retrying:

```javascript
const request = () =>
  fetch('https://openrouter.ai/api/v1/responses', {
    method: 'POST',
    headers: {
      Authorization: `Bearer ${process.env.OPENROUTER_API_KEY}`,
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({ model: 'openai/gpt-4o-mini', input: 'Hello' }),
  });

let res = await request();
if (res.status === 429 || res.status === 503 || res.status === 402) {
  const retryAfter = Number(res.headers.get('Retry-After'));
  if (Number.isFinite(retryAfter) && retryAfter > 0) {
    await new Promise((r) => setTimeout(r, retryAfter * 1000));
    await res.body?.cancel(); // release the rejected response before retrying
    res = await request(); // retry the request
  }
}

console.log(res.status);
console.log(JSON.stringify(await res.json(), null, 2));
```

```python
import os
import time
import json
import requests

def request():
    return requests.post(
        'https://openrouter.ai/api/v1/responses',
        headers={
            'Authorization': f"Bearer {os.environ['OPENROUTER_API_KEY']}",
            'Content-Type': 'application/json',
        },
        json={'model': 'openai/gpt-4o-mini', 'input': 'Hello'},
    )

res = request()
if res.status_code in (429, 503, 402):
    try:
        retry_after = float(res.headers.get('Retry-After', ''))
    except ValueError:
        retry_after = 0
    if retry_after > 0:
        time.sleep(retry_after)
        res = request()  # retry the request

print(res.status_code)
print(json.dumps(res.json(), indent=2))
```

```go
package main

import (
	"bytes"
	"encoding/json"
	"fmt"
	"io"
	"net/http"
	"os"
	"strconv"
	"time"
)

func request() *http.Response {
	body := []byte(`{"model":"openai/gpt-4o-mini","input":"Hello"}`)
	req, _ := http.NewRequest("POST", "https://openrouter.ai/api/v1/responses", bytes.NewReader(body))
	req.Header.Set("Authorization", "Bearer "+os.Getenv("OPENROUTER_API_KEY"))
	req.Header.Set("Content-Type", "application/json")
	res, err := http.DefaultClient.Do(req)
	if err != nil {
		panic(err)
	}
	return res
}

func main() {
	res := request()
	if res.StatusCode == 429 || res.StatusCode == 503 || res.StatusCode == 402 {
		retryAfter, err := strconv.ParseFloat(res.Header.Get("Retry-After"), 64)
		if err == nil && retryAfter > 0 {
			res.Body.Close()
			time.Sleep(time.Duration(retryAfter * float64(time.Second)))
			res = request() // retry the request
		}
	}
	defer res.Body.Close()

	fmt.Println(res.StatusCode)
	data, _ := io.ReadAll(res.Body)
	var out bytes.Buffer
	if err := json.Indent(&out, data, "", "  "); err != nil {
		panic(err)
	}
	fmt.Println(out.String())
}
```

```text
request() {
  curl -s -D headers.txt -o body.json -w '%{http_code}' https://openrouter.ai/api/v1/responses \
    -H "Authorization: Bearer $OPENROUTER_API_KEY" \
    -H "Content-Type: application/json" \
    -d '{ "model": "openai/gpt-4o-mini", "input": "Hello" }'
}

status=$(request)
if [[ $status == 429 || $status == 503 || $status == 402 ]]; then
  retry_after=$(awk -F': *' 'tolower($1) == "retry-after" { print $2 + 0 }' headers.txt)
  if [[ -n $retry_after && $retry_after -gt 0 ]]; then
    sleep "$retry_after"
    status=$(request) # retry the request
  fi
fi

echo "$status"
jq . body.json
```
Output

```text
200
{
  "id": "gen-1794947361-xGTFZYnUpZTVSMDbfHvy",
  "object": "response",
  "created_at": 1794947361,
  "model": "openai/gpt-4o-mini",
  "status": "completed",
  "completed_at": 1794947362,
  "output": [
    {
      "id": "msg_tmp_0h0lrl20rbzp",
      "type": "message",
      "role": "assistant",
      "status": "completed",
      "content": [
        {
          "type": "output_text",
          "text": "Hello! How can I assist you today?",
          "annotations": [],
          "logprobs": []
        }
      ]
    }
  ],
  "error": null,
  "incomplete_details": null,
  "access_programs": null,
  "tools": [],
  "tool_choice": "auto",
  "parallel_tool_calls": true,
  "max_output_tokens": null,
  "temperature": 1,
  "top_p": 1,
  "presence_penalty": 0,
  "frequency_penalty": 0,
  "top_logprobs": 0,
  "max_tool_calls": null,
  "metadata": {},
  "background": false,
  "previous_response_id": null,
```

## Moderation errors <a id="moderation-errors"></a>
If your input was flagged, the `error.metadata` will contain information about the issue. The shape of the metadata is as follows:

```text
type ModerationErrorMetadata = {
  reasons: string[]; // Why your input was flagged
  flagged_input: string; // The text segment that was flagged, limited to 100 characters. If the flagged input is longer than 100 characters, it will be truncated in the middle and replaced with ...
  provider_name: string; // The name of the provider that requested moderation
  model_slug: string;
};
```

## Budget errors <a id="budget-errors"></a>
When a guardrail budget, a workspace budget, or the key’s own limit is spent, the request is rejected with a `403` before it reaches a provider. The message ends with the figures (`` $X of $Y used; resets <ISO instant>. ``), and `error.metadata` carries the same values as fields so you can branch on them:

```json
{
  "error": {
    "code": 403,
    "message": "Budget limit exceeded (weekly limit). Contact your org admin. $52.00 of $50.00 used; resets 2026-10-12T00:00:00.000Z.",
    "metadata": {
      "limit_source": "openrouter_guardrail_budget",
      "remedy_hint": "Wait for the budget window to reset (see metadata.resets_at), or ask your org admin to raise the guardrail budget.",
      "scope": "workspace_default_member",
      "limit_usd": 50,
      "spend_usd": 52,
      "resets_at": "2026-10-12T00:00:00.000Z"
    }
  }
}
```

```mermaid
block-beta
columns 2
  h_0["<b>Field</b>"]
  h_1["<b>Meaning</b>"]
  c_0_0["`limit_source`"]
  c_0_1["`openrouter_guardrail_budget`, `openrouter_workspace_budget`, or `openrouter_key_limit`"]
  c_1_0["`scope`"]
  c_1_1["Which layer blocked: `workspace_default_member`, `workspace_default_key`, `member`, `api_key`, `workspace`, or `key_l..."]
  c_2_0["`limit_usd`"]
  c_2_1["The budget’s limit in USD"]
  c_3_0["`spend_usd`"]
  c_3_1["The spend counted against it in the current window"]
  c_4_0["`resets_at`"]
  c_4_1["ISO 8601 UTC instant the window rolls over, or `null` for a lifetime budget"]
  c_5_0["`remedy_hint`"]
  c_5_1["A one-line next step for people reading logs; branch on `limit_source`, not on this text"]
```text

| Field | Meaning |
|---|---|
| `limit_source` | `openrouter_guardrail_budget`, `openrouter_workspace_budget`, or `openrouter_key_limit` |
| `scope` | Which layer blocked: `workspace_default_member`, `workspace_default_key`, `member`, `api_key`, `workspace`, or `key_limit`, as listed by `` GET /api/v1/key `` |
| `limit_usd` | The budget’s limit in USD |
| `spend_usd` | The spend counted against it in the current window |
| `resets_at` | ISO 8601 UTC instant the window rolls over, or `null` for a lifetime budget |
| `remedy_hint` | A one-line next step for people reading logs; branch on `limit_source`, not on this text |

`` GET /api/v1/key `` reports the same budgets before they block, under `budgets` and `effective_budget`; see [Budget limits](/docs/api_reference/limits#budget-limits).

## Guardrail errors <a id="guardrail-errors"></a>
On inference endpoints (`/chat/completions`, `/responses`, `/messages`), a request can be blocked before it reaches a provider — for example by a content filter or prompt-injection detector configured via [guardrails](/docs/guides/features/guardrails). When this happens, the response is a `403` with a message describing the block reason. The OpenRouter-shaped body below applies to `/chat/completions` and `/responses`; on `/messages` the block is returned as an Anthropic `permission_error` envelope (see [Anthropic Messages](#anthropic-messages-apiv1messages) below), with `openrouter_metadata` still carried at the top level when opted in:

```text
{
  "error": {
    "code": 403,
    "message": "Request blocked: prompt injection patterns detected",
    "metadata": {
      "patterns": ["ignore all previous instructions"]
    }
  }
}
```text
When you opt in to [router metadata](/docs/guides/routing/routers/router-metadata) via the `` X-OpenRouter-Experimental-Metadata: enabled `` header, the 403 response also includes the full `openrouter_metadata` object with routing context and a `pipeline` array detailing the guardrail stages that ran:

```text
{
  "error": {
    "code": 403,
    "message": "Request blocked: prompt injection patterns detected",
    "metadata": {
      "patterns": ["ignore all previous instructions"]
    }
  },
  "openrouter_metadata": {
    "requested": "openai/gpt-4o",
    "strategy": "direct",
    "region": "iad",
    "summary": "available=1",
    "attempt": 1,
    "is_byok": false,
    "endpoints": {
      "total": 1,
      "available": [
        { "provider": "OpenAI", "model": "openai/gpt-4o", "selected": false }
      ]
    },
    "pipeline": [
      {
        "type": "guardrail",
        "name": "regex_pi_detection",
        "guardrail_id": "grd_abc123",
        "guardrail_scope": "api-key",
        "summary": "Blocked: prompt injection detected (1 pattern matched)",
        "data": {
          "action": "blocked",
          "detected": true,
          "engines": ["regex"],
          "patterns": ["ignore all previous instructions"]
        }
      }
    ]
  }
}
```text
The `openrouter_metadata` object follows the same shape as on successful responses — see [Pipeline Stages](/docs/guides/routing/routers/router-metadata#pipeline-stages) for the full stage type and field reference.

## Provider errors <a id="provider-errors"></a>
OpenRouter normalizes every upstream provider error into the stable, typed `error_type` vocabulary documented under [Typed Error Codes](#typed-error-codes). The same `error_type` values describe what went wrong whether the provider error arrives in a non-streaming response body or as a mid-stream SSE event. Native protocol codes (the Anthropic `error.type`, the Responses `error.code`) are best-effort and can differ between formats — `error_type` is the field to rely on across all of them.
For Chat Completions, a provider error that interrupts generation carries `error_type` inside `error.metadata`:

```text
{
  "error": {
    "code": 429,
    "message": "Rate limit exceeded",
    "metadata": {
      "error_type": "rate_limit_exceeded",
      "provider_code": "rate_limited"
    }
  }
}
```text
The same value is carried on mid-stream errors and on the Anthropic and Responses skins — see [Skin-Specific Error Formats](#skin-specific-error-formats) for the exact wire location in each format.

### Masking and raw provider details <a id="masking-and-raw-provider-details"></a>
When a request fails with a `500`, the `message` is replaced with a generic string and `provider_code` and `openrouter_metadata` are omitted, but `error_type` is still present (`server`).
For non-500 errors, the upstream provider’s own error code is surfaced in `error.metadata.provider_code` when available. Opt-in routing context (which provider was selected, fallback attempts, etc.) is carried in the `openrouter_metadata` object when the request sets `X-OpenRouter-Metadata` — it follows the same shape as on successful responses (routing-summary fields only; see [Pipeline Stages](/docs/guides/routing/routers/router-metadata#pipeline-stages)).

## When no content is generated <a id="when-no-content-is-generated"></a>
Occasionally, the model may not generate any content. This typically occurs when:

- The model is warming up from a cold start
- The system is scaling up to handle more requests
- A reasoning model spent the whole `max_tokens` budget on reasoning. The response is a `200` with `` finish_reason: "length" ``, empty `content`, and `usage.completion_tokens_details.reasoning_tokens` close to `usage.completion_tokens`. Retrying does not help; raise `max_tokens` or cap reasoning instead. See [Reasoning tokens and max\_tokens](/docs/guides/best-practices/reasoning-tokens#reasoning-tokens-and-max_tokens).
Warm-up times usually range from a few seconds to a few minutes, depending on the model and provider.
If you encounter persistent no-content issues, consider implementing a simple retry mechanism or trying again with a different provider or model that has more recent activity.
In some cases, you may still be charged for the prompt processing cost by the upstream provider, even if no content is generated.

## Streaming error formats <a id="streaming-error-formats"></a>
When using streaming mode (`` stream: true ``), errors are handled differently depending on when they occur:

### Pre-stream errors <a id="pre-stream-errors"></a>
Errors that occur before any tokens are sent follow the standard error format above, with appropriate HTTP status codes. At this stage the HTTP response hasn’t been committed yet, so OpenRouter can:

- Return a proper HTTP error status (4xx/5xx)
- Silently retry with a different provider endpoint if [fallback routing](/docs/guides/routing/provider-selection) is enabled
- Apply rate-limit or auth checks before any work begins
You’ll see pre-stream errors for issues like invalid API keys, malformed requests, or when every available provider endpoint is exhausted before streaming starts.

### Mid-stream errors <a id="mid-stream-errors"></a>
OpenRouter sends you the HTTP `` 200 OK `` status and headers as soon as the provider accepts the request. That happens before the model produces a single token, and an HTTP status is final once sent.
Every failure after that point is therefore reported inside the response instead of in the status. A streaming request receives an SSE error event; a non-streaming request receives an error body. This includes provider errors that arrive before any token. Failover also stops once part of the answer has reached you, since your application already holds output from the first provider.
Common causes of mid-stream errors:

- **Provider disconnect** — the upstream connection drops after partial output (network issue, provider crash, load balancer timeout)
- **Provider timeout** — the model stops responding mid-generation and the read deadline expires
- **Token limit hit during generation** — the model reaches `max_tokens` or the context window fills up while producing output
- **Output content filter** — a content moderation system flags generated text after some of it was already streamed
- **Provider overload** — the upstream returns a rate-limit or capacity error after beginning to stream

> [!NOTE]
> If an attempt fails before any tokens reach you, OpenRouter automatically tries a backup provider. The `` 200 OK `` has already been sent by then, so the status stays `200` even when every provider fails — the last error reaches you in the response body.
On Chat Completions (`/api/v1/chat/completions`), mid-stream errors are sent as Server-Sent Events (SSE) with a unified structure that includes both the error details and a completion choice. The Responses API uses its own event types; see [Responses API](#responses-api-apiv1responses).

```text
type MidStreamError = {
  id: string;
  object: 'chat.completion.chunk';
  created: number;
  model: string;
  provider: string;
  error: {
    code: number;       // HTTP status code (e.g. 400, 429, 502)
    message: string;
    metadata?: {
      error_type: string;     // Typed error code — see table below
      provider_code?: string; // Original upstream error code (omitted on 500s)
    };
  };
  choices: [{
    index: 0;
    delta: { content: '' };
    finish_reason: 'error';
    native_finish_reason?: string;
  }];
};
```text
Example SSE data:

```text
data: {"id":"gen-abc123","object":"chat.completion.chunk","created":1234567890,"model":"openai/gpt-4o","provider":"OpenAI","error":{"code":429,"message":"Rate limit exceeded","metadata":{"error_type":"rate_limit_exceeded"}},"choices":[{"index":0,"delta":{"content":""},"finish_reason":"error"}]}
```text
Key characteristics:

- The error appears at the **top level** alongside standard response fields
- `error.metadata.error_type` carries a typed code you can switch on programmatically — see [Typed Error Codes](#typed-error-codes) for the full list
- A `choices` array is included with `` finish_reason: "error" `` to properly terminate the stream
- The HTTP status remains `` 200 OK ``, because the headers were sent before the error occurred
- The stream is terminated after this event
- On 500-class errors, `error.message` is replaced with a generic string and `provider_code` is omitted to prevent leaking upstream details

#### Non-streaming requests <a id="non-streaming-requests"></a>
Non-streaming requests send the status at the same point. If the provider returns headers and then fails, you receive a `` 200 OK `` whose JSON body holds only an `error` object and no `choices`; its `id` identifies the generation when you report the failure. Check the body for an `error` field even on a `200`, rather than relying on the status alone.

## Typed error codes <a id="typed-error-codes"></a>
When a provider error reaches your application, OpenRouter tags it with a canonical `error_type` string — both on the non-streaming response body and on mid-stream SSE events. Use this value, not the HTTP status code alone, to programmatically distinguish error categories. It is stable across all three API skins even when the native protocol code is lossy.
Where `error_type` appears depends on the skin and path:

- **Chat Completions**: `error.metadata.error_type` — on the mid-stream error chunk (see [Mid-Stream Errors](#mid-stream-errors)) and on the non-streaming response when a provider error interrupts generation.
- **Anthropic Messages**: `error.error_type` on the SSE `error` event and the non-streaming error envelope.
- **Responses**: top-level `error_type` on the failed response, for both the streaming `response.failed` event and the non-streaming JSON body.
The HTTP status each `error_type` maps to is listed in the tables below.

### Token and length limits <a id="token-and-length-limits"></a>

```mermaid
block-beta
columns 3
  h_0["<b>`error_type`</b>"]
  h_1["<b>HTTP Status</b>"]
  h_2["<b>Description</b>"]
  c_0_0["`context_length_exceeded`"]
  c_0_1["400"]
  c_0_2["The combined input and output tokens exceed the model’s context window."]
  c_1_0["`max_tokens_exceeded`"]
  c_1_1["400"]
  c_1_2["Generation stopped because the output token limit (`max_output_tokens` on the Responses API, `max_tokens` or `max_com..."]
  c_2_0["`token_limit_exceeded`"]
  c_2_1["400"]
  c_2_2["A token budget enforced by OpenRouter (e.g. credit-based cap) was exceeded."]
  c_3_0["`string_too_long`"]
  c_3_1["400"]
  c_3_2["A single string field in the request (system prompt, user message, etc.) exceeded the provider’s per-field character ..."]
```text

| `error_type` | HTTP Status | Description |
|---|---|---|
| `context_length_exceeded` | 400 | The combined input and output tokens exceed the model’s context window. |
| `max_tokens_exceeded` | 400 | Generation stopped because the output token limit (`max_output_tokens` on the Responses API, `max_tokens` or `max_completion_tokens` on Chat Completions) was reached. |
| `token_limit_exceeded` | 400 | A token budget enforced by OpenRouter (e.g. credit-based cap) was exceeded. |
| `string_too_long` | 400 | A single string field in the request (system prompt, user message, etc.) exceeded the provider’s per-field character limit. |


### Authentication and authorization <a id="authentication-and-authorization"></a>

```mermaid
block-beta
columns 3
  h_0["<b>`error_type`</b>"]
  h_1["<b>HTTP Status</b>"]
  h_2["<b>Description</b>"]
  c_0_0["`authentication`"]
  c_0_1["401"]
  c_0_2["The API key is missing, invalid, or revoked. If OpenRouter rejected your OpenRouter credential, see Troubleshooting 4..."]
  c_1_0["`permission_denied`"]
  c_1_1["403"]
  c_1_2["The key is valid but lacks the required permission or the request was blocked by a guardrail."]
  c_2_0["`payment_required`"]
  c_2_1["402"]
  c_2_2["The account or API key has insufficient credits. and retry."]
```text

| `error_type` | HTTP Status | Description |
|---|---|---|
| `authentication` | 401 | The API key is missing, invalid, or revoked. If OpenRouter rejected your OpenRouter credential, see [Troubleshooting 401 errors](/docs/api_reference/authentication#troubleshooting-401-errors) for what each message means. |
| `permission_denied` | 403 | The key is valid but lacks the required permission or the request was blocked by a [guardrail](/docs/guides/features/guardrails). |
| `payment_required` | 402 | The account or API key has insufficient credits.  and retry. |


### Rate limiting and availability <a id="rate-limiting-and-availability"></a>

```mermaid
block-beta
columns 3
  h_0["<b>`error_type`</b>"]
  h_1["<b>HTTP Status</b>"]
  h_2["<b>Description</b>"]
  c_0_0["`rate_limit_exceeded`"]
  c_0_1["429"]
  c_0_2["Request- or token-level rate limit hit. Respect the `Retry-After` header before retrying."]
  c_1_0["`provider_overloaded`"]
  c_1_1["503"]
  c_1_2["The upstream provider is temporarily overloaded. Retry after a short delay."]
  c_2_0["`provider_unavailable`"]
  c_2_1["502"]
  c_2_2["The upstream provider returned an invalid or empty response. OpenRouter may auto-retry with another provider if fallb..."]
```text

| `error_type` | HTTP Status | Description |
|---|---|---|
| `rate_limit_exceeded` | 429 | Request- or token-level rate limit hit. Respect the `Retry-After` header before retrying. |
| `provider_overloaded` | 503 | The upstream provider is temporarily overloaded. Retry after a short delay. |
| `provider_unavailable` | 502 | The upstream provider returned an invalid or empty response. OpenRouter may auto-retry with another provider if fallback routing is enabled. |


### Request validation <a id="request-validation"></a>

```mermaid
block-beta
columns 3
  h_0["<b>`error_type`</b>"]
  h_1["<b>HTTP Status</b>"]
  h_2["<b>Description</b>"]
  c_0_0["`invalid_request`"]
  c_0_1["400"]
  c_0_2["A request parameter is malformed or missing."]
  c_1_0["`invalid_prompt`"]
  c_1_1["400"]
  c_1_2["A specific message in the request (`input` on the Responses API, `messages` on Chat Completions) is invalid (e.g. uns..."]
  c_2_0["`not_found`"]
  c_2_1["404"]
  c_2_2["The requested resource (model, file, etc.) does not exist."]
  c_3_0["`precondition_failed`"]
  c_3_1["412"]
  c_3_2["A precondition header (e.g. `If-Match`) was not satisfied."]
  c_4_0["`payload_too_large`"]
  c_4_1["413"]
  c_4_2["The request body exceeds the maximum allowed size."]
  c_5_0["`unprocessable`"]
  c_5_1["422"]
  c_5_2["The request is syntactically valid but semantically unprocessable."]
```text

| `error_type` | HTTP Status | Description |
|---|---|---|
| `invalid_request` | 400 | A request parameter is malformed or missing. |
| `invalid_prompt` | 400 | A specific message in the request (`input` on the Responses API, `messages` on Chat Completions) is invalid (e.g. unsupported role, empty content). |
| `not_found` | 404 | The requested resource (model, file, etc.) does not exist. |
| `precondition_failed` | 412 | A precondition header (e.g. `If-Match`) was not satisfied. |
| `payload_too_large` | 413 | The request body exceeds the maximum allowed size. |
| `unprocessable` | 422 | The request is syntactically valid but semantically unprocessable. |


### Content policy <a id="content-policy"></a>

```mermaid
block-beta
columns 3
  h_0["<b>`error_type`</b>"]
  h_1["<b>HTTP Status</b>"]
  h_2["<b>Description</b>"]
  c_0_0["`content_policy_violation`"]
  c_0_1["403"]
  c_0_2["The input or output was flagged by a content filter that runs separately from the model (provider- or OpenRouter-leve..."]
  c_1_0["`refusal`"]
  c_1_1["403"]
  c_1_2["The provider reported a model refusal as an error rather than as output (e.g. Anthropic’s “refused to respond” / usag..."]
```text

| `error_type` | HTTP Status | Description |
|---|---|---|
| `content_policy_violation` | 403 | The input or output was flagged by a content filter that runs separately from the model (provider- or OpenRouter-level), such as Gemini’s `SAFETY` block. |
| `refusal` | 403 | The provider reported a model refusal as an error rather than as output (e.g. Anthropic’s “refused to respond” / usage-policy error envelopes). `error.message` carries the provider’s explanation when one is available. |

Both policy types share one status: the request was understood and declined, so it is a 403 regardless of whether the model or a filter around it made the call, and regardless of the provider’s own wire status. The two `error_type` values only tell you which mechanism declined it. `metadata.provider_name`, `metadata.provider_code`, and `metadata.raw` identify who declined and carry the provider’s verbatim payload. The status is the same for every provider and skin, whether the block is the HTTP response or arrives mid-stream (in which case it is the `code` inside the error body, since the HTTP line was already committed).
A refusal that the model produces as its own completed output is not an error. When the provider answers successfully with a refusal (e.g. Anthropic’s `` stop_reason: "refusal" ``), each API keeps its native successful shape: Chat Completions returns `message.refusal` with `` finish_reason: "content_filter" ``, and the Responses API returns `` status: "incomplete" `` with `` incomplete_details.reason: "content_filter" `` and a `refusal` content part. Fallback to another model still runs before any output is returned when routing allows it.

### Image errors <a id="image-errors"></a>

```mermaid
block-beta
columns 3
  h_0["<b>`error_type`</b>"]
  h_1["<b>HTTP Status</b>"]
  h_2["<b>Description</b>"]
  c_0_0["`invalid_image`"]
  c_0_1["400"]
  c_0_2["An image in the request is corrupt or unreadable."]
  c_1_0["`image_too_large`"]
  c_1_1["400"]
  c_1_2["An image exceeds the provider’s maximum file size or pixel dimensions."]
  c_2_0["`image_too_small`"]
  c_2_1["400"]
  c_2_2["An image is below the provider’s minimum pixel dimensions."]
  c_3_0["`unsupported_image_format`"]
  c_3_1["400"]
  c_3_2["The image format is not supported by the provider."]
  c_4_0["`image_not_found`"]
  c_4_1["404"]
  c_4_2["The referenced image URL or file ID could not be resolved."]
  c_5_0["`image_download_failed`"]
  c_5_1["400"]
  c_5_2["OpenRouter could not download the image from the provided URL (DNS failure, timeout, non-200 response, etc.)."]
```text

| `error_type` | HTTP Status | Description |
|---|---|---|
| `invalid_image` | 400 | An image in the request is corrupt or unreadable. |
| `image_too_large` | 400 | An image exceeds the provider’s maximum file size or pixel dimensions. |
| `image_too_small` | 400 | An image is below the provider’s minimum pixel dimensions. |
| `unsupported_image_format` | 400 | The image format is not supported by the provider. |
| `image_not_found` | 404 | The referenced image URL or file ID could not be resolved. |
| `image_download_failed` | 400 | OpenRouter could not download the image from the provided URL (DNS failure, timeout, non-200 response, etc.). |


### Generic <a id="generic"></a>

```mermaid
block-beta
columns 3
  h_0["<b>`error_type`</b>"]
  h_1["<b>HTTP Status</b>"]
  h_2["<b>Description</b>"]
  c_0_0["`server`"]
  c_0_1["500"]
  c_0_2["An unexpected internal error. The upstream error message is masked on this type."]
  c_1_0["`timeout`"]
  c_1_1["504"]
  c_1_2["The provider did not respond within the allowed time."]
  c_2_0["`unmapped`"]
  c_2_1["500"]
  c_2_2["An upstream error that doesn’t map to any known category. `error.metadata.provider_code` may contain the original code."]
```text

| `error_type` | HTTP Status | Description |
|---|---|---|
| `server` | 500 | An unexpected internal error. The upstream error message is masked on this type. |
| `timeout` | 504 | The provider did not respond within the allowed time. |
| `unmapped` | 500 | An upstream error that doesn’t map to any known category. `error.metadata.provider_code` may contain the original code. |


## Skin-specific error formats <a id="skin-specific-error-formats"></a>
OpenRouter exposes three API skins. Each translates the same internal provider error types into its own wire format, for non-streaming responses and in-stream errors alike. In every case `error_type` is the stable field; the wire location differs per skin.

### Chat Completions (`/api/v1/chat/completions`) <a id="chat-completions-/api/v1/chat/completions"></a>
Mid-stream errors appear as a `chat.completion.chunk` with a top-level `error` object (shape shown [above](#mid-stream-errors)). The `error.metadata.error_type` field carries the typed code.
For non-streaming requests where a provider error occurs, the error is embedded in the final response alongside any partial content:

```text
{
  "choices": [{
    "message": { "role": "assistant", "content": "partial output..." },
    "finish_reason": "error",
    "error": {
      "code": 502,
      "message": "Provider disconnected mid-stream",
      "metadata": { "error_type": "provider_unavailable" }
    }
  }]
}
```text

### Responses API (`/api/v1/responses`) <a id="responses-api-/api/v1/responses"></a>
The Responses API maps internal error types to the OpenAI Responses error code set. The mapping is narrower — many distinct internal types collapse to `server_error` — so the precise reason is preserved in a top-level `error_type` field on the response, outside the native `error` object:

```mermaid
block-beta
columns 2
  h_0["<b>Internal `error_type`</b>"]
  h_1["<b>Responses API `code`</b>"]
  c_0_0["`rate_limit_exceeded`"]
  c_0_1["`rate_limit_exceeded`"]
  c_1_0["`context_length_exceeded`, `invalid_request`, `refusal`"]
  c_1_1["`invalid_prompt`"]
  c_2_0["`content_policy_violation`"]
  c_2_1["`image_content_policy_violation`"]
  c_3_0["`authentication`, `provider_overloaded`, `provider_unavailable`, `timeout`, `server`"]
  c_3_1["`server_error`"]
  c_4_0["All others (including `invalid_prompt`)"]
  c_4_1["`server_error`"]
```text

| Internal `error_type` | Responses API `code` |
|---|---|
| `rate_limit_exceeded` | `rate_limit_exceeded` |
| `context_length_exceeded`, `invalid_request`, `refusal` | `invalid_prompt` |
| `content_policy_violation` | `image_content_policy_violation` |
| `authentication`, `provider_overloaded`, `provider_unavailable`, `timeout`, `server` | `server_error` |
| All others (including `invalid_prompt`) | `server_error` |

Both the streaming terminal event and the non-streaming JSON body carry the canonical `error_type` at the top level of the response object. For example, an authentication failure collapses to the native `server_error` code but keeps `` error_type: "authentication" ``:

```text
{
  "id": "resp_abc123",
  "status": "failed",
  "error": { "code": "server_error", "message": "Invalid credentials" },
  "error_type": "authentication"
}
```text
OpenRouter ends a failed stream with a `response.failed` event. The stream schema also defines a plain `error` event (upstream OpenAI behavior), so handling both is safe:

1. **`response.failed`** — terminal event when the response could not complete:

```text
{
  "type": "response.failed",
  "response": {
    "id": "resp_abc123",
    "status": "failed",
    "error": { "code": "server_error", "message": "Internal server error" },
    "error_type": "server"
  }
}
```text
2. **`error`** — plain error event defined by the stream schema; the fields sit directly on the event:

```text
{
  "type": "error",
  "code": "invalid_api_key",
  "message": "Invalid API key provided",
  "param": null,
  "sequence_number": 3
}
```text

#### Error code transformations <a id="error-code-transformations"></a>
Certain token/length error codes reported by the upstream provider are transformed into a completed-but-truncated response instead of a failure. On the Responses API the response has `` status: "incomplete" `` and `` incomplete_details.reason: "max_output_tokens" `` (streams end with a `response.incomplete` event); on Chat Completions the same case is `` finish_reason: "length" ``.

```mermaid
block-beta
columns 2
  h_0["<b>Upstream error code</b>"]
  h_1["<b>Result on `/api/v1/responses`</b>"]
  c_0_0["`context_length_exceeded` (with `` param: 'input' ``, or an overflow message)"]
  c_0_1["terminal failure (see below)"]
  c_1_0["`context_length_exceeded` (output budget)"]
  c_1_1["`` status: 'incomplete' ``, `` incomplete_details.reason: 'max_output_tokens' ``"]
  c_2_0["`max_tokens_exceeded`"]
  c_2_1["`` status: 'incomplete' ``, `` incomplete_details.reason: 'max_output_tokens' ``"]
  c_3_0["`token_limit_exceeded`"]
  c_3_1["`` status: 'incomplete' ``, `` incomplete_details.reason: 'max_output_tokens' ``"]
  c_4_0["`string_too_long`"]
  c_4_1["`` status: 'incomplete' ``, `` incomplete_details.reason: 'max_output_tokens' ``"]
```text

| Upstream error code | Result on `/api/v1/responses` |
|---|---|
| `context_length_exceeded` (with `` param: "input" ``, or an overflow message) | terminal failure (see below) |
| `context_length_exceeded` (output budget) | `` status: "incomplete" ``, `` incomplete_details.reason: "max_output_tokens" `` |
| `max_tokens_exceeded` | `` status: "incomplete" ``, `` incomplete_details.reason: "max_output_tokens" `` |
| `token_limit_exceeded` | `` status: "incomplete" ``, `` incomplete_details.reason: "max_output_tokens" `` |
| `string_too_long` | `` status: "incomplete" ``, `` incomplete_details.reason: "max_output_tokens" `` |

The exception is a length error reported against the `input` itself (the prompt overflowed the context window). Retrying cannot succeed, so it is a terminal failure: a non-streaming request gets an error status, and a stream ends with `response.failed` carrying `` error.code: "invalid_prompt" ``. This allows graceful handling of output-limit errors without treating them as failures.

### Anthropic Messages (`/api/v1/messages`) <a id="anthropic-messages-/api/v1/messages"></a>
The Anthropic Messages skin maps internal types to Anthropic-native error type strings:

```mermaid
block-beta
columns 2
  h_0["<b>Internal `error_type`</b>"]
  h_1["<b>Anthropic `error.type`</b>"]
  c_0_0["`authentication`"]
  c_0_1["`authentication_error`"]
  c_1_0["`permission_denied`"]
  c_1_1["`permission_error`"]
  c_2_0["`payment_required`"]
  c_2_1["`billing_error`"]
  c_3_0["`not_found`, `image_not_found`"]
  c_3_1["`not_found_error`"]
  c_4_0["`rate_limit_exceeded`"]
  c_4_1["`rate_limit_error`"]
  c_5_0["`provider_overloaded`, `timeout`"]
  c_5_1["`overloaded_error`"]
  c_6_0["`context_length_exceeded`, `content_policy_violation`, `refusal`, `invalid_request`, …"]
  c_6_1["`invalid_request_error`"]
  c_7_0["`provider_unavailable`, `server`, `unmapped`, …"]
  c_7_1["`api_error`"]
```text

| Internal `error_type` | Anthropic `error.type` |
|---|---|
| `authentication` | `authentication_error` |
| `permission_denied` | `permission_error` |
| `payment_required` | `billing_error` |
| `not_found`, `image_not_found` | `not_found_error` |
| `rate_limit_exceeded` | `rate_limit_error` |
| `provider_overloaded`, `timeout` | `overloaded_error` |
| `context_length_exceeded`, `content_policy_violation`, `refusal`, `invalid_request`, … | `invalid_request_error` |
| `provider_unavailable`, `server`, `unmapped`, … | `api_error` |

Because the native `error.type` is lossy (many internal types collapse to `api_error`), the canonical `error_type` is added inside the `error` object alongside it. This holds for both the non-streaming error envelope and mid-stream SSE `error` events.
Non-streaming error envelope (pre-Router errors such as authentication failures carry a `null` `request_id`; post-Router errors carry the `gen-` generation ID):

```text
{
  "type": "error",
  "error": {
    "type": "authentication_error",
    "message": "Invalid credentials",
    "error_type": "authentication"
  },
  "request_id": null
}
```text
Mid-stream errors are emitted as an SSE `error` event with the same shape:

```text
{
  "type": "error",
  "error": {
    "type": "overloaded_error",
    "message": "Provider is temporarily overloaded",
    "error_type": "provider_overloaded"
  }
}
```text

## Debugging <a id="debugging"></a>
To inspect the exact request body OpenRouter sends to the upstream provider, set `debug.echo_upstream_body` on a streaming request. [Debugging Requests](/docs/api_reference/debugging) shows the [option shape](/docs/api_reference/debugging#debug-option-shape), [usage examples](/docs/api_reference/debugging#usage) for [Chat Completions](/docs/api_reference/debugging#chat-completions) and the [Responses API](/docs/api_reference/debugging#responses-api), the [debug response format](/docs/api_reference/debugging#debug-response-format) for [Chat Completions](/docs/api_reference/debugging#chat-completions-response-format) and the [Responses API](/docs/api_reference/debugging#responses-api-response-format), [important notes](/docs/api_reference/debugging#important-notes), [use cases](/docs/api_reference/debugging#use-cases), and [privacy and redaction](/docs/api_reference/debugging#privacy-and-redaction).

> [!NOTE]
> The debug flag should **not be used in production environments**. It is intended for development and debugging purposes only, as it may potentially return sensitive information included in the request that was not intended to be visible elsewhere.
