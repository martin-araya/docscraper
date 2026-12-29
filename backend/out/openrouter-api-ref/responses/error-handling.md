
> [!NOTE]
> **Stateless Only**
> This API is **stateless** - each request is independent and no conversation state is persisted between requests. You must include the full conversation history in each request. Requests that set `` store: true `` or a non-null `previous_response_id` are rejected with a `400` error.
The Responses API returns structured error responses that follow a consistent format.

## Error Response Format <a id="error-response-format"></a>
All errors follow this structure:

```json
{
  "error": {
    "code": "invalid_prompt",
    "message": "Detailed error description"
  },
  "metadata": null
}
```

### Error Codes <a id="error-codes"></a>
The API uses the following error codes:

```mermaid
block-beta
columns 3
  h_0["<b>Code</b>"]
  h_1["<b>Description</b>"]
  h_2["<b>Equivalent HTTP Status</b>"]
  c_0_0["`invalid_prompt`"]
  c_0_1["Request or prompt validation failed (context length exceeded, invalid request fields)"]
  c_0_2["400"]
  c_1_0["`rate_limit_exceeded`"]
  c_1_1["Too many requests"]
  c_1_2["429"]
  c_2_0["`image_content_policy_violation`"]
  c_2_1["Input or output flagged by a content filter"]
  c_2_2["403"]
  c_3_0["`permission_denied`"]
  c_3_1["A well-formed request declined by a policy gate, such as an Alignment plugin block or a HIPAA refusal"]
  c_3_2["403"]
  c_4_0["`server_error`"]
  c_4_1["Internal server error, authentication failure, provider overloaded/unavailable, or timeout"]
  c_4_2["500+"]
```text

| Code | Description | Equivalent HTTP Status |
|---|---|---|
| `invalid_prompt` | Request or prompt validation failed (context length exceeded, invalid request fields) | 400 |
| `rate_limit_exceeded` | Too many requests | 429 |
| `image_content_policy_violation` | Input or output flagged by a content filter | 403 |
| `permission_denied` | A well-formed request declined by a policy gate, such as an Alignment plugin block or a HIPAA refusal | 403 |
| `server_error` | Internal server error, authentication failure, provider overloaded/unavailable, or timeout | 500+ |

These codes are a reduced mapping of the [internal typed error codes](/docs/api_reference/errors-and-debugging#typed-error-codes). Multiple internal error types collapse into each Responses API code — for example, `context_length_exceeded` and `invalid_request` both surface as `invalid_prompt` here.

### Canonical `error_type` Field <a id="canonical-error_type-field"></a>
Because the native `error.code` vocabulary is lossy (many distinct errors collapse to `server_error`), failed responses also include a top-level `error_type` field that carries the precise canonical error type:

```text
{
  "id": "resp_abc123",
  "status": "failed",
  "error": { "code": "server_error", "message": "Invalid credentials" },
  "error_type": "authentication"
}
```text
The `error_type` value matches one of the [typed error codes](/docs/api_reference/errors-and-debugging#typed-error-codes) and is stable across all OpenRouter API formats. Use it to programmatically distinguish error categories when the native `code` is ambiguous.
