# Crawlora The RealReal API client for PHP (`crawlora/therealreal`)

This PHP package calls Crawlora's hosted The RealReal API at `https://api.crawlora.net/api/v1`. It exposes 11 endpoints covering luxury consignment listings, designer and category catalogs, and filters. It does not call or scrape The RealReal directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=therealreal-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=therealreal-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=therealreal-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=therealreal-php-pricing)

## Install

```sh
composer require crawlora/therealreal
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=therealreal-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=therealreal-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Therealreal\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("therealreal-categories", []);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 11 API operations.

## Supported The RealReal API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-therealreal/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=therealreal-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=therealreal-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-therealreal). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-therealreal/blob/main/docs/usage.md).
