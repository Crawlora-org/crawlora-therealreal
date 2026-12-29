# Crawlora The RealReal API client for Java

The official Java client for Crawlora's hosted The RealReal API. It exposes 11 endpoints covering luxury consignment listings, designer and category catalogs, and filters. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=therealreal-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=therealreal-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=therealreal-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=therealreal-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-therealreal</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=therealreal-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=therealreal-java-console) to get an API key.

```java
import net.crawlora.therealreal.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.categories(Map.of());
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported The RealReal API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-therealreal/blob/main/docs/usage.md) also lists parameters and response details.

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

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=therealreal-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-therealreal)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=therealreal-java-api-docs)
