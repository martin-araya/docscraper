---
title: Track LLM tokens - Polar
source_url: https://polar.sh/docs/features/usage-based-billing/ingestion-strategies/llm-strategy
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:58.661446Z'
content_hash: 31d817cf2b6fb3e6c43f9739da5abd9fc3cc208675b3105a930fafb2efa1a91a
breadcrumbs: []
parent: null
order: 66
license: null
---

Track usage

# Track LLM tokens <a id="page-title"></a>

Send token usage for every LLM call from TypeScript or Python, record its cost by hand or from a gateway like the Vercel AI Gateway, OpenRouter or Router, and create a meter that sums it.
To track LLM usage, send one event per model call with its token counts, and create a meter that sums them. Bill for the meter, or use it only to see what each customer consumes and costs you. This page shows both, plus how to record what each call cost you.
The examples use the sandbox and API version `2027-01`, with the sample customer `user_123` and the event name `ai_usage`. See [Usage](/docs/concepts/usage) for how events and meters work.
## TypeScript <a id="typescript"></a>
The LLM strategy from `@polar-sh/ingestion` wraps the model or client you already call. Every call through it sends an event with its token usage. It works with:

| Library | Versions | You wrap |
|---|---|---|
| [AI SDK](#ai-sdk) | 5, 6 and 7 | A model, like `openai("gpt-4.1-nano")` or `gateway("openai/gpt-4o")` |
| [TanStack AI](#tanstack-ai) | 1.x | A text adapter |
| [OpenAI SDK](#openai-sdk) | 7.x | An `OpenAI` client |
| [Anthropic SDK](#anthropic-sdk) | 0.130 and later | An `Anthropic` client |
| [Effect AI](#effect-ai) | `effect` 4.2 and later | Nothing. Provide a layer |
Requires Node.js 24 or later and `@polar-sh/sdk` 1.4.0 or later. Strategies for S3 and streams are on [Ingestion strategies](/docs/features/usage-based-billing/ingestion-strategies/ingestion-strategy).
Every example imports one shared Polar client. It queues events and sends them to Polar in batches:
polar.ts

```javascript
import { createPolar } from "@polar-sh/sdk/2027-01";

export const polar = createPolar({
  accessToken: process.env.POLAR_ACCESS_TOKEN!,
  environment: "sandbox",
});
```
The examples flush the queue with `after(() => polar.flush())` so no events are left behind when the function stops. See [Send queued events](/docs/features/usage-based-billing/ingestion-strategies/ingestion-strategy#send-queued-events).

### AI SDK <a id="ai-sdk"></a>

```bash
pnpm add @polar-sh/ingestion @polar-sh/sdk@^1.4.0 ai @ai-sdk/openai
```

```javascript
import { openai } from "@ai-sdk/openai";
import { Ingestion } from "@polar-sh/ingestion";
import { LLMStrategy } from "@polar-sh/ingestion/strategies/LLM";
import { generateText } from "ai";
import { after } from "next/server";
import { polar } from "./polar";

const llm = Ingestion(polar)
  .strategy(new LLMStrategy(openai("gpt-4.1-nano")))
  .ingest("ai_usage");

export async function POST(request: Request) {
  const { prompt }: { prompt: string } = await request.json();

  const model = llm.client({ external_customer_id: "user_123" });
  const { text } = await generateText({ model, prompt });

  after(() => polar.flush());

  return Response.json({ text });
}
```
Pass the user’s ID from your session instead of `"user_123"`. The wrapped model works with `generateText`, `streamText` and anything built on them. With `streamText`, the event goes out when the stream finishes.

### TanStack AI <a id="tanstack-ai"></a>
Wrap a TanStack AI text adapter. `.client()` returns the adapter, ready for `chat()`. Each model call in a tool loop sends its own event, and so does structured output.

```bash
pnpm add @polar-sh/ingestion @polar-sh/sdk@^1.4.0 @tanstack/ai @tanstack/ai-openai
```

```javascript
import { Ingestion } from "@polar-sh/ingestion";
import { LLMStrategy } from "@polar-sh/ingestion/strategies/LLM";
import { chat } from "@tanstack/ai";
import { openaiText } from "@tanstack/ai-openai";
import { after } from "next/server";
import { polar } from "./polar";

const llm = Ingestion(polar)
  .strategy(new LLMStrategy(openaiText("gpt-4o")))
  .ingest("ai_usage");

export async function POST(request: Request) {
  const { messages, threadId } = await request.json();

  const adapter = llm.client({ external_customer_id: "user_123" });
  const { text } = await chat({ adapter, threadId, messages, stream: false });

  after(() => polar.flush());

  return Response.json({ text });
}
```
A run that fails after the provider answered still sends the tokens it used, when the adapter reports them.

### OpenAI SDK <a id="openai-sdk"></a>
Wrap an `OpenAI` client. `.client()` returns a copy of it, and every Chat Completions or Responses call made with that copy sends an event. That includes `parse()`, `stream()`, `runTools()` and `responses.compact()`.

```bash
pnpm add @polar-sh/ingestion @polar-sh/sdk@^1.4.0 openai
```

```javascript
import { Ingestion } from "@polar-sh/ingestion";
import { LLMStrategy } from "@polar-sh/ingestion/strategies/LLM";
import { after } from "next/server";
import OpenAI from "openai";
import { polar } from "./polar";

const llm = Ingestion(polar)
  .strategy(new LLMStrategy(new OpenAI()))
  .ingest("ai_usage");

export async function POST(request: Request) {
  const { prompt }: { prompt: string } = await request.json();

  const openai = llm.client({ external_customer_id: "user_123" });
  const response = await openai.responses.create({ model: "gpt-4o", input: prompt });

  after(() => polar.flush());

  return Response.json({ text: response.output_text });
}
```
OpenAI only reports the usage of a streamed chat completion when asked. The strategy asks for you by adding `stream_options: { include_usage: true }`, unless you set it yourself. The stream then ends with one extra chunk whose `choices` is empty.
Only the call that generates sends an event, so retrieving a response later doesn’t count it twice. A background response (`background: true`) sends nothing. The event’s `model` is the dated name the API reports, like `gpt-4o-2024-08-06`.

### Anthropic SDK <a id="anthropic-sdk"></a>
Wrap an `Anthropic` client. `.client()` returns a copy of it, and every Messages call made with that copy sends an event, streamed or not. That includes `messages.stream()`, `messages.parse()`, the tool runner and `beta.messages`.

```bash
pnpm add @polar-sh/ingestion @polar-sh/sdk@^1.4.0 @anthropic-ai/sdk
```

```python
import Anthropic from "@anthropic-ai/sdk";
import { Ingestion } from "@polar-sh/ingestion";
import { LLMStrategy } from "@polar-sh/ingestion/strategies/LLM";
import { after } from "next/server";
import { polar } from "./polar";

const llm = Ingestion(polar)
  .strategy(new LLMStrategy(new Anthropic()))
  .ingest("ai_usage");

export async function POST(request: Request) {
  const { prompt }: { prompt: string } = await request.json();

  const anthropic = llm.client({ external_customer_id: "user_123" });
  const text = await anthropic.messages
    .stream({
      model: "claude-sonnet-5-5",
      max_tokens: 4096,
      messages: [{ role: "user", content: prompt }],
    })
    .finalText();

  after(() => polar.flush());

  return Response.json({ text });
}
```
Anthropic reports cache reads and writes apart from the input tokens. The strategy adds both to `inputTokens`, and sends each one on its own as part of the [token breakdown](#the-event-it-sends).
A streamed message sends its event when it finishes, so a stream you abort sends nothing. Token counting and message batches send nothing either. The Bedrock and Vertex clients are untested.

### Effect AI <a id="effect-ai"></a>
Meter Effect AI calls by providing `PolarMetering.layer()` next to your model layer instead of wrapping the model. It hooks into Effect AI’s `Telemetry.CurrentSpanTransformer` to track `generateText`, `generateObject`, `streamText` and `Chat` across any `@effect/ai-*` provider, including OpenAI, Anthropic, OpenRouter and Amazon Bedrock.
Requires `effect` 4.2 or later.

```bash
pnpm add @polar-sh/ingestion @polar-sh/sdk@^1.4.0 effect @effect/ai-openai
```

```javascript
import { OpenAiClient, OpenAiLanguageModel } from "@effect/ai-openai";
import { PolarMetering } from "@polar-sh/ingestion/effect";
import { Config, Effect, Layer } from "effect";
import { LanguageModel } from "effect/ai";
import { FetchHttpClient } from "effect/http";
import { polar } from "./polar";

const OpenAi = OpenAiClient.layerConfig({
  apiKey: Config.Redacted("OPENAI_API_KEY"),
}).pipe(Layer.provide(FetchHttpClient.layer));

const AppLive = Layer.mergeAll(
  OpenAiLanguageModel.model("gpt-5"),
  PolarMetering.layer({ polar, eventName: "ai_usage" }),
).pipe(Layer.provide(OpenAi));

const program = LanguageModel.generateText({ prompt: "Summarize this invoice" }).pipe(
  PolarMetering.withCustomer({ external_customer_id: "user_123" }),
);

const response = await Effect.runPromise(program.pipe(Effect.provide(AppLive)));
```
A call only sends an event when it has both a customer and an event name. Calls missing either are skipped silently. Set the customer once at the request boundary with `PolarMetering.withCustomer()`. Deeper in your code, use `PolarMetering.withEvent()` to send a different event for specific calls (overriding the layer’s `eventName`), or `PolarMetering.unmetered` to leave a call out even inside a customer or event scope:

```javascript
const summarize = LanguageModel.generateText({ prompt: "Summarize this invoice" }).pipe(
  PolarMetering.withEvent("ai_summary"),
);

const chat = LanguageModel.generateText({ prompt }).pipe(
  PolarMetering.withEvent("ai_chat", {
    metadata: () => ({ feature: "chat" }),
  }),
);

const moderate = LanguageModel.generateText({ prompt }).pipe(PolarMetering.unmetered);

const handler = Effect.all([summarize, chat, moderate]).pipe(
  PolarMetering.withCustomer({ external_customer_id: "user_123" }),
);
```
All three work on both an `Effect` and a `Stream`, and they compose independently. An inner `withCustomer()` or `withEvent()` overrides an outer one, like any Effect context. `withEvent()` also takes its own `cost` and `metadata` callbacks: each replaces the layer’s rather than merging, and anything you omit falls back to the layer. If you leave `eventName` off `PolarMetering.layer({ polar })`, metering is opt-in and only calls inside `withEvent()` send an event.
With `streamText`, wrap the `Stream` itself rather than the effect that runs it:

```javascript
const stream = LanguageModel.streamText({ prompt }).pipe(
  PolarMetering.withCustomer({ external_customer_id: "user_123" }),
);
```
Streams only report usage at the end. If a stream is interrupted or stops early (such as with `Stream.take` or when a client disconnects), nothing is sent, even though the provider still bills the tokens. The same happens when `generateText` fails after the response arrives, for example when a tool handler fails.
The event’s `model` is the model that served the response, as reported by the provider. When Anthropic falls back to another model, the call is reported under the fallback model. `vendor` comes from Effect AI’s provider name, like `openai` or `anthropic`. Because `@effect/ai-openai-compat` reports `openai` for every host, pass `vendor` on the layer (such as `vendor: "groq"`) when pointing it elsewhere.
With Anthropic, the [token breakdown](#the-event-it-sends) includes 1-hour cache writes and thinking tokens. With `@effect/ai-openrouter`, Polar picks up the cost OpenRouter reports, as described in [Let a gateway report it](#let-a-gateway-report-it). To compute `cost` or `metadata` yourself, pass them on the layer or `withEvent()`. They work like [`.cost()`](#set-it-yourself) and the second argument of `.ingest()`, and both receive `ctx._llm`.
The layer flushes queued events with `polar.flush()` when its scope closes, such as at the end of `Effect.runPromise` or when you dispose a `ManagedRuntime`. If a runtime outlives each request, as in a serverless function, run `PolarMetering.flush` after each request instead, such as `after(() => runtime.runPromise(PolarMetering.flush))`. It waits for the request’s events to be queued before flushing, which calling `polar.flush()` directly doesn’t.
Effect AI runs a single `Telemetry.CurrentSpanTransformer`. If your app already has one, pass it to the Polar layer with `Layer.provide` so Polar runs yours first and then its own. Providing another transformer anywhere else (like with `Effect.provideService` inside your program) replaces Polar’s and nothing gets sent:

```text
PolarMetering.layer({ polar, eventName: "ai_usage" }).pipe(Layer.provide(MyTransformer));
```

## The event it sends <a id="the-event-it-sends"></a>
Event

```json
{
  "name": "ai_usage",
  "external_customer_id": "user_123",
  "metadata": {
    "strategy": "LLM",
    "_llm": {
      "vendor": "openai.responses",
      "model": "gpt-4.1-nano",
      "input_tokens": 58,
      "uncached_input_tokens": 58,
      "cache_read_input_tokens": 0,
      "output_tokens": 19,
      "total_tokens": 77,
      "reasoning_output_tokens": 0
    }
  }
}
```
`vendor` is the AI SDK provider ID for an AI SDK model, the adapter’s provider for TanStack AI, `openai` or `anthropic` for those clients, and the provider name for Effect AI. The `_llm` object is what Polar reads for the **By Model** and **By Vendor** views in [Cost insights](/docs/features/cost-insights/introduction).
When a provider reports prompt caching or reasoning usage, `_llm` breaks those counts out alongside the totals:

| Key | Description |
|---|---|
| `uncached_input_tokens` | Input tokens neither read from nor written to the prompt cache |
| `cache_read_input_tokens` | Input tokens read from the prompt cache |
| `cache_write_input_tokens` | Input tokens written to the prompt cache (all retention tiers) |
| `cache_write_1h_input_tokens` | Subset of `cache_write_input_tokens` written with 1-hour retention |
| `reasoning_output_tokens` | Subset of `output_tokens` spent on reasoning |
`input_tokens` equals `uncached_input_tokens` + `cache_read_input_tokens` + `cache_write_input_tokens`, with any omitted key counting as `0`. `uncached_input_tokens` is always sent. The other counts are omitted when the provider doesn’t report them, rather than sent as `0` (for example, OpenAI doesn’t report cache writes).
These breakdown keys require API version `2027-01`, which the examples use. Older versions drop them.

## Record the cost <a id="record-the-cost"></a>
Record what each call cost you, and [Cost insights](/docs/features/cost-insights/introduction) compares it with what each customer pays you. The cost goes on the event as [`_cost`](/docs/features/cost-insights/introduction#cost-events), in cents.

### Let a gateway report it <a id="let-a-gateway-report-it"></a>
A **gateway** is a service between your app and the model providers. It calls the model for you and bills you for each call. It knows what it charged, including cache discounts and tools it ran for you, like web search. The strategy copies that amount onto the event.
You don’t keep a price table. The cost stays right when a provider changes its prices or you switch models. The strategy reads the cost from three gateways:

| Gateway | You wrap |
|---|---|
| [Vercel AI Gateway](https://vercel.com/docs/ai-gateway) | An AI SDK model from `gateway()` |
| [OpenRouter](https://openrouter.ai) | A model from `@openrouter/ai-sdk-provider` on AI SDK 6 or later, a TanStack AI adapter like `openRouterText()` from `@tanstack/ai-openrouter`, an `OpenAI` client pointed at OpenRouter, or an `@effect/ai-openrouter` model with the [Effect AI layer](#effect-ai) |
| [Router](https://docs.router.com/) | An `@ai-sdk/openai` model on AI SDK 6 or later, or an `OpenAI` client, pointed at Router’s Responses API |
Vercel AI Gateway
OpenRouter (AI SDK)
OpenRouter (OpenAI SDK)
Router

```javascript
import { gateway } from "ai";

const llm = Ingestion(polar)
  .strategy(new LLMStrategy(gateway("openai/gpt-4o")))
  .ingest("ai_usage");
```

```javascript
import { createOpenRouter } from "@openrouter/ai-sdk-provider";

const openrouter = createOpenRouter({ apiKey: process.env.OPENROUTER_API_KEY });

const llm = Ingestion(polar)
  .strategy(new LLMStrategy(openrouter("openai/gpt-4o")))
  .ingest("ai_usage");
```

```python
import OpenAI from "openai";

const openrouter = new OpenAI({
  baseURL: "https://openrouter.ai/api/v1",
  apiKey: process.env.OPENROUTER_API_KEY,
});

const llm = Ingestion(polar)
  .strategy(new LLMStrategy(openrouter))
  .ingest("ai_usage");
```

```javascript
import { createOpenAI } from "@ai-sdk/openai";

const router = createOpenAI({
  name: "router",
  baseURL: "https://api.router.com/v1",
  apiKey: process.env.ROUTER_API_KEY,
});

const llm = Ingestion(polar)
  .strategy(new LLMStrategy(router("gpt-5-mini")))
  .ingest("ai_usage");
```
No `.cost()` needed. Call `.client()` and use the result as in the examples above. With `@effect/ai-openrouter`, leave out the `cost` option.
The gateways differ when you use your own provider key. The Vercel AI Gateway charges nothing for the call, so the event has no cost. OpenRouter charges only its fee, and reports what the provider charged next to it. The strategy adds the two together. If OpenRouter doesn’t report the provider’s charge, the event gets no `_cost`. The fee alone would make the call look cheaper than it was. Router reports the provider’s list price, so the event has a cost either way.
A few setups get no reported cost. Use `.cost()` for these:

- An OpenAI or Anthropic client pointed at the Vercel AI Gateway. Only an AI SDK model gets the cost back.
- `@openrouter/ai-sdk-provider` on AI SDK 5, which doesn’t expose raw usage data to detect BYOK calls.
- A TanStack AI adapter that doesn’t report a cost.
- Router’s Chat Completions and Anthropic Messages APIs. Router reports a cost only on its Responses API.

### Set it yourself <a id="set-it-yourself"></a>
Add `.cost()` to work out the cost from the token counts and the model. It replaces any cost a gateway reported:

```text
// Cents per million tokens
const prices: Record<string, { input: number; cachedInput: number; output: number }> = {
  "gpt-4o-2024-08-06": { input: 250, cachedInput: 125, output: 1000 },
  "gpt-4o-mini-2024-07-18": { input: 15, cachedInput: 7.5, output: 60 },
};

const llm = Ingestion(polar)
  .strategy(new LLMStrategy(new OpenAI()))
  .cost((ctx) => {
    const { model, inputTokens, cacheReadInputTokens = 0, outputTokens } = ctx._llm;
    const price = prices[model];
    if (!price) return { amount: 0, currency: "usd" };

    const uncached = (inputTokens - cacheReadInputTokens) * price.input;
    const cached = cacheReadInputTokens * price.cachedInput;
    const output = outputTokens * price.output;

    return { amount: (uncached + cached + output) / 1_000_000, currency: "usd" };
  })
  .ingest("ai_usage");
```
Use your provider’s current rates. `ctx._llm` holds the token counts in camelCase. `inputTokens` includes the cached tokens, which providers bill at a lower rate. Anthropic bills cache writes above the input rate (1.25x for a 5-minute cache, 2x for a 1-hour cache). To price those at their own rates, read `uncachedInputTokens`, `cacheReadInputTokens`, `cacheWriteInputTokens`, `cacheWrite1hInputTokens` and `reasoningOutputTokens`. Any of these but `uncachedInputTokens` is `undefined` when the provider didn’t report it.

## Python: PydanticAI <a id="python-pydanticai"></a>
There’s no strategy package for Python. Read the usage from the run and send it with `polar.track()`, which queues the event and sends it in a batch.
With FastAPI, `PolarMiddleware` opens one shared client when your app starts and sends what’s left in the queue when it shuts down:

```bash
pip install "polar-sdk[fastapi]>=1.4.0" pydantic-ai
```

```python
import os

from fastapi import FastAPI
from pydantic import BaseModel
from pydantic_ai import Agent

from my_app.auth import User
from polar.integrations.fastapi import PolarDependency, PolarMiddleware
from polar.v2027_01 import PolarAsync

app = FastAPI()
app.add_middleware(
    PolarMiddleware,
    client_class=PolarAsync,
    access_token=os.environ["POLAR_ACCESS_TOKEN"],
    environment="sandbox",
)

PolarClient = PolarDependency[PolarAsync]
agent = Agent("openai:gpt-4.1-nano")

class Question(BaseModel):
    prompt: str

@app.post("/answer")
async def answer(question: Question, user: User, polar: PolarClient) -> dict[str, str]:
    result = await agent.run(question.prompt)
    usage = result.usage

    await polar.track(
        name="ai_usage",
        external_customer_id=str(user.id),
        metadata={
            "_llm": {
                "vendor": "openai",
                "model": "gpt-4.1-nano",
                "input_tokens": usage.input_tokens,
                "cache_read_input_tokens": usage.cache_read_tokens,
                "output_tokens": usage.output_tokens,
                "total_tokens": usage.total_tokens,
            },
        },
    )
    return {"text": result.output}
```
`User` stands for your app’s authenticated-user dependency. Its ID must be the customer’s [external ID](/docs/integrate/external-ids) in Polar.
On Vercel, install the `vercel` Python package. The middleware then flushes the queue after each request without holding up the response.
Without FastAPI, open the client yourself with `async with PolarAsync(...) as polar:`. See [Send queued events before your process stops](/docs/features/usage-based-billing/event-ingestion#send-queued-events-before-your-process-stops).
This uses PydanticAI 2.x, where `result.usage` is a property. To record the cost, add `"_cost": {"amount": ..., "currency": "usd"}` next to `_llm`, with the amount in cents.
To include the rest of the [cached and reasoning tokens](#the-event-it-sends), add the breakdown fields to `_llm` (requires PydanticAI 2.58+, which defaults unreported counts to `0`):

```text
"uncached_input_tokens": usage.input_tokens - usage.cache_read_tokens - usage.cache_write_tokens,
"cache_write_input_tokens": usage.cache_write_tokens,
"cache_write_1h_input_tokens": usage.cache_write_1h_tokens,
"reasoning_output_tokens": usage.output_reasoning_tokens,
```
The same pattern works for any Python LLM client: read the token counts from its response and send them.

## Create the meter <a id="create-the-meter"></a>
Sum `_llm.total_tokens` across `ai_usage` events. The same meter works for events from every example on this page.

<!-- tab: CLI -->

```bash
polar meters create --name "AI tokens" --unit token \
  --filter '{"conjunction":"and","clauses":[{"property":"name","operator":"eq","value":"ai_usage"}]}' \
  --aggregation '{"func":"sum","property":"_llm.total_tokens"}'
```
<!-- tab: Prompt -->

```text
Create a meter called "AI tokens" in my Polar sandbox organization that sums _llm.total_tokens across ai_usage events, with the token unit.
```
To bill input and output tokens at different rates, create separate meters summing `_llm.input_tokens` and `_llm.output_tokens` and attach a metered price to each. To price cached input separately, split the input meter into `_llm.uncached_input_tokens`, `_llm.cache_read_input_tokens` and `_llm.cache_write_input_tokens`. Make sure every metered event includes those keys, since events without them won’t contribute to the split meters. See [Usage-based pricing](/docs/features/usage-based-billing/billing).

## Verify it works <a id="verify-it-works"></a>
Make one call as `user_123`, then open **Catalog → Meters → AI tokens**. The call’s tokens and recent matching events show on the **Overview** tab. Or run:

```bash
polar meters quantities <meter-id> --external-customer-id user_123 \
  --start-timestamp 2026-11-01T00:00:00Z --end-timestamp 2026-12-01T00:00:00Z --interval day
```

## Learn more <a id="learn-more"></a>

| Resource | Description |
|---|---|
| [Ingestion strategies](/docs/features/usage-based-billing/ingestion-strategies/ingestion-strategy) | S3, stream and OpenTelemetry strategies |
| [Send events](/docs/features/usage-based-billing/event-ingestion) | Event fields, batching and limits |
| [Meters](/docs/features/usage-based-billing/meters) | Filters, aggregations and units |
| [Usage-based pricing](/docs/features/usage-based-billing/billing) | Charge per token |
| [Credits](/docs/features/usage-based-billing/credits) | Include tokens in a plan |
| [Cost insights](/docs/features/cost-insights/introduction) | Compare token costs with revenue per customer |
