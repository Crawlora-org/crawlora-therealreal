# The RealReal clients for Crawlora

Official Crawlora client packages for the hosted The RealReal API. Access 11 API endpoints covering luxury consignment listings, designer and category catalogs, and filters from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape The RealReal locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by The RealReal or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=therealreal-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=therealreal-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=therealreal-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=therealreal-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/therealreal`](javascript/README.md)
- Python: [`crawlora-therealreal`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-therealreal`](go.mod)
- Ruby: [`crawlora-therealreal`](ruby/README.md)
- Java: [`net.crawlora:crawlora-therealreal:0.1.0`](java/README.md)
- PHP: [`crawlora/therealreal`](php/README.md)
- Rust: [`crawlora-therealreal`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=therealreal-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=therealreal-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=therealreal-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 11 selected public The RealReal API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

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

## License

MIT. See [LICENSE](LICENSE).
