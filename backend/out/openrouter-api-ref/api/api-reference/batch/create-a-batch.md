curl --request POST \
  --url https://openrouter.ai/api/v1/batches \
  --header 'Authorization: Bearer <token>' \
  --header 'Content-Type: application/json' \
  --data '
{
  "endpoint": "/v1/chat/completions",
  "model": "openai/gpt-4o",
  "requests": [
    {
      "body": {
        "messages": [
          {
            "content": "Summarize ...",
            "role": "user"
          }
        ],
        "model": "openai/gpt-4o"
      },
      "custom_id": "req-0001"
    }
  ]
}
'

```json
{
  "completion_window": "24h",
  "created_at": 123,
  "endpoint": "<string>",
  "error": {
    "message": "<string>"
  },
  "expires_at": 123,
  "finalized_at": 123,
  "id": "<string>",
  "model": "<string>",
  "object": "batch",
  "provider": "<string>",
  "request_counts": {
    "completed": 123,
    "failed": 123,
    "total": 123
  },
  "results": [
    {
      "custom_id": "<string>",
      "error": {
        "message": "<string>",
        "param": "<string>",
        "type": "<string>",
        "error_type": "rate_limit_exceeded"
      },
      "id": "<string>",
      "response": {
        "body": {
          "choices": [
            {
              "finish_reason": "stop",
              "index": 123,
              "logprobs": {
                "content": [
                  {
                    "bytes": [
                      123
                    ],
                    "logprob": 123,
                    "token": "<string>",
                    "top_logprobs": [
                      {
                        "bytes": [
                          123
                        ],
                        "logprob": 123,
                        "token": "<string>"
                      }
                    ]
                  }
                ],
                "refusal": null
              },
              "message": {
                "content": "<string>",
                "refusal": "<string>",
                "role": "assistant",
                "annotations": [
                  {
                    "file": {
                      "content": [
                        {
                          "text": "Quarterly revenue grew 12%.",
                          "type": "text"
                        }
                      ],
                      "hash": "abc123",
                      "name": "report.pdf"
                    },
                    "type": "url_citation"
                  }
                ],
                "images": [
                  {
                    "image_url": {
                      "url": "<string>"
                    },
                    "type": "image_url"
                  }
                ],
                "reasoning": "<string>",
                "reasoning_details": [
                  {
                    "summary": "The model analyzed the problem by first identifying key constraints, then evaluating possible solutions...",
                    "type": "reasoning.summary"
                  }
                ],
                "tool_calls": [
                  {
                    "function": {
                      "arguments": "<string>",
                      "name": "<string>"
                    },
                    "id": "<string>",
                    "index": 123,
                    "type": "function"
                  }
                ]
              },
              "native_finish_reason": "<string>"
            }
          ],
          "created": 123,
          "id": "<string>",
          "model": "<string>",
          "object": "chat.completion",
          "alignment": {
            "calls": [
              {
                "call": 1,
                "outcome": "allowed",
                "rules": [
                  {
                    "applicable": true,
                    "broken": false,
                    "probability": 0.04
                  }
                ]
              }
            ]
          },
          "debug": {
            "echo_upstream_body": {},
            "timings": {
              "epoch_ms": 123,
              "event": "adapter_request",
              "start_ms": 123
            }
          },
          "openrouter_metadata": {
            "attempt": 1,
            "endpoints": {
              "available": [
                {
                  "model": "openai/gpt-4o",
                  "provider": "OpenAI",
                  "selected": true
                }
              ],
              "total": 1
            },
            "generation_time": 2016,
            "is_byok": false,
            "region": "iad",
            "requested": "openai/gpt-4o",
            "strategy": "direct",
            "summary": "available=1, selected=OpenAI"
          },
          "provider": "<string>",
          "safeguard_results": [
            {
              "status": {
                "tool_uses": {
                  "toolu_01ABC": {
                    "outcome": "not_flagged",
                    "type": "evaluated"
                  }
                },
                "type": "available"
              },
              "type": "dangerous_tool_use"
            }
          ],
          "service_tier": "<string>",
          "system_fingerprint": "<string>",
          "usage": {
            "completion_tokens": 123,
            "prompt_tokens": 123,
            "total_tokens": 123,
            "completion_tokens_details": {
              "audio_tokens": 123,
              "image_tokens": 123,
              "reasoning_tokens": 123
            },
            "prompt_tokens_details": {
              "audio_tokens": 123,
              "cache_write_tokens": 123,
              "cached_tokens": 123,
              "file_tokens": 123,
              "video_tokens": 123
            },
            "server_tool_use": {
              "tool_calls_executed": 123,
              "tool_calls_requested": 123,
              "web_search_requests": 123
            },
            "server_tool_use_details": {
              "tool_calls_executed": 123,
              "tool_calls_requested": 123,
              "web_search_requests": 123
            }
          }
        },
        "request_id": "<string>",
        "status_code": 123
      }
    }
  ],
  "status": "validating",
  "usage": {
    "completion_tokens": 123,
    "prompt_tokens": 123,
    "total_tokens": 123,
    "cache_creation": {
      "ephemeral_1h_input_tokens": 0,
      "ephemeral_5m_input_tokens": 100
    },
    "completion_tokens_details": {
      "audio_tokens": 123,
      "image_tokens": 123,
      "reasoning_tokens": 123
    },
    "cost": 123,
    "cost_details": {
      "upstream_inference_completions_cost": 0.0004,
      "upstream_inference_cost": null,
      "upstream_inference_prompt_cost": 0.0008
    },
    "is_byok": true,
    "iterations": [
      {
        "cache_creation": null,
        "cache_creation_input_tokens": 0,
        "cache_read_input_tokens": 0,
        "input_tokens": 100,
        "output_tokens": 50,
        "type": "message"
      }
    ],
    "prompt_tokens_details": {
      "audio_tokens": 123,
      "cache_write_tokens": 123,
      "cached_tokens": 123,
      "file_tokens": 123,
      "video_tokens": 123
    },
    "server_tool_use": {
      "tool_calls_executed": 123,
      "tool_calls_requested": 123,
      "web_search_requests": 123
    },
    "service_tier": "<string>",
    "speed": "standard"
  },
  "output": {
    "uri": "gs://my-bucket/openrouter-batch/output/org_abc/batch_123/batch_123/prediction-model-2026-01-01T00:00:00.000000Z"
  }
}
```

```json
{
  "error": {
    "code": 400,
    "message": "custom_id is required on requests[0]."
  }
}
```

```json
{
  "error": {
    "code": 401,
    "message": "No auth credentials found."
  }
}
```

```json
{
  "error": {
    "code": 402,
    "message": "Insufficient balance for this batch."
  }
}
```

```json
{
  "error": {
    "code": 403,
    "message": "The selected provider or model is not allowed."
  }
}
```

```json
{
  "error": {
    "code": 404,
    "message": "Batch not found."
  }
}
```

```json
{
  "error": {
    "code": 413,
    "message": "Batch input exceeds the 200 MB payload limit."
  }
}
```

```json
{
  "error": {
    "code": 422,
    "message": "The batch request could not be processed."
  }
}
```

```json
{
  "error": {
    "code": 429,
    "message": "Rate limit exceeded."
  }
}
```

```json
{
  "error": {
    "code": 500,
    "message": "Internal server error."
  }
}
```

```json
{
  "error": {
    "code": 502,
    "message": "Upstream batch-api is unavailable."
  }
}
```
