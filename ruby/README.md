# Crawlora The RealReal API client for Ruby (`crawlora-therealreal`)

This Ruby gem calls Crawlora's hosted The RealReal API at `https://api.crawlora.net/api/v1`. It exposes 11 endpoints covering luxury consignment listings, designer and category catalogs, and filters; it does not call or scrape The RealReal directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=therealreal-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=therealreal-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=therealreal-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=therealreal-ruby-pricing)

## Install

```ruby
gem "crawlora-therealreal"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=therealreal-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=therealreal-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/therealreal"

client = Crawlora::Therealreal::Client.new
result = client.request("therealreal-categories", JSON.parse("{}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 11 API operations.

```ruby
client = Crawlora::Therealreal::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported The RealReal API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-therealreal/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=therealreal-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=therealreal-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-therealreal) for account setup, the API operation reference, and release history.
