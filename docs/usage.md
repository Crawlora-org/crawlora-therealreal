# The RealReal API endpoint reference and client usage

This reference lists all 11 public The RealReal API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/therealreal`, `crawlora-therealreal`, and `crawlora-therealreal` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape The RealReal locally; Crawlora is independent from and not endorsed by The RealReal or its owners.

The package tracks the public API contract revision `sha256:eb1fd9f59923637d7bc999444695132ec251289c0a1731ec209c871f8de73564` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `therealreal`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `autocomplete` | `autocomplete` | `therealreal.autocomplete` | `GET /therealreal/autocomplete` | `term` (query, required) | Get The RealReal search-box suggestions |
| `categories` | `categories` | `therealreal.categories` | `GET /therealreal/categories` | — | Get The RealReal category browse taxonomy |
| `category` | `category` | `therealreal.category` | `GET /therealreal/category` | `path` (query, required), `on_sale` (query, optional), `available` (query, optional), `sort` (query, optional; values: `newest`, `lowest_price`, `highest_price`, `sold`, `most_obsessed`), `after` (query, optional) | Browse The RealReal listings by category |
| `collection` | `collection` | `therealreal.collection` | `GET /therealreal/collection` | `slug` (query, required), `after` (query, optional) | Browse The RealReal listings by curated collection |
| `collections` | `collections` | `therealreal.collections` | `GET /therealreal/collections` | — | Get The RealReal curated collection slugs |
| `conditions` | `conditions` | `therealreal.conditions` | `GET /therealreal/conditions` | — | Get The RealReal condition-grading value space |
| `designer` | `designer` | `therealreal.designer` | `GET /therealreal/designer` | `slug` (query, required), `on_sale` (query, optional), `available` (query, optional), `sort` (query, optional; values: `newest`, `lowest_price`, `highest_price`, `sold`, `most_obsessed`), `after` (query, optional) | Browse The RealReal listings by designer |
| `designers` | `designers` | `therealreal.designers` | `GET /therealreal/designers` | `category` (query, optional) | Get The RealReal designer directory |
| `listing` | `listing` | `therealreal.listing` | `GET /therealreal/listing` | `url` (query, required) | Get a The RealReal listing detail |
| `search` | `search` | `therealreal.search` | `GET /therealreal/search` | `query` (query, required), `category_id` (query, optional), `designer_id` (query, optional), `condition_id` (query, optional), `price_from` (query, optional), `price_to` (query, optional), `on_sale` (query, optional), `available` (query, optional), `sort` (query, optional; values: `recommended`, `newest`, `lowest_price`, `highest_price`, `sold`, `most_obsessed`), `after` (query, optional) | Search The RealReal luxury consignment listings |
| `similar` | `similar` | `therealreal.similar` | `GET /therealreal/similar` | `product_id` (query, required) | Get The RealReal similar-item recommendations |

## Client forms

- JavaScript: import `TheRealRealClient` (also exported as `Client`) from `@crawlora-org/therealreal`; use `new TheRealRealClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `TheRealRealClient` (also exported as `Client`) from `crawlora_therealreal`; use `with TheRealRealClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncTheRealRealClient`, used with `async with` and `await`.
- Rust: add `crawlora-therealreal` with Cargo; import `Client` and the generated operation parameter struct, then call `client.therealreal.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-therealreal/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
