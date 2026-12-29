# @crawlora-org/therealreal — The RealReal API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted The RealReal API.
It exposes 11 API endpoints for luxury consignment listings, designer and category catalogs, and filters through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=therealreal-javascript-homepage). It does not run a browser or scrape The RealReal locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by The RealReal or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=therealreal-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=therealreal-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=therealreal-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=therealreal-javascript-pricing)

## Install

```sh
npm install @crawlora-org/therealreal
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=therealreal-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=therealreal-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { TheRealRealClient } from "@crawlora-org/therealreal";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new TheRealRealClient({ apiKey });
const result1 = await client.categories({});
console.log(result1);
const result2 = await client.search({ query: "gucci bag" });
console.log(result2);
```

The client also exports `Client` as an alias for `TheRealRealClient`. Operation
methods are available directly in camelCase and through the `therealreal`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-therealreal/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-therealreal/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported The RealReal API endpoints

This package exposes each route below as a direct method and through the `therealreal` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-therealreal/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/therealreal/autocomplete` | `therealreal-autocomplete` | Get The RealReal search-box suggestions |
| `GET` | `/therealreal/categories` | `therealreal-categories` | Get The RealReal category browse taxonomy |
| `GET` | `/therealreal/category` | `therealreal-category` | Browse The RealReal listings by category |
| `GET` | `/therealreal/collection` | `therealreal-collection` | Browse The RealReal listings by curated collection |
| `GET` | `/therealreal/collections` | `therealreal-collections` | Get The RealReal curated collection slugs |
| `GET` | `/therealreal/conditions` | `therealreal-conditions` | Get The RealReal condition-grading value space |
| `GET` | `/therealreal/designer` | `therealreal-designer` | Browse The RealReal listings by designer |
| `GET` | `/therealreal/designers` | `therealreal-designers` | Get The RealReal designer directory |
| `GET` | `/therealreal/listing` | `therealreal-listing` | Get a The RealReal listing detail |
| `GET` | `/therealreal/search` | `therealreal-search` | Search The RealReal luxury consignment listings |
| `GET` | `/therealreal/similar` | `therealreal-similar` | Get The RealReal similar-item recommendations |

## Configuration

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
