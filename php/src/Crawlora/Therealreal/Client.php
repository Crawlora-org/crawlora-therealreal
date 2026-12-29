<?php

declare(strict_types=1);

namespace Crawlora\Therealreal;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'therealreal';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 11;
    public const OPERATION_IDS = ["therealreal-autocomplete", "therealreal-categories", "therealreal-category", "therealreal-collection", "therealreal-collections", "therealreal-conditions", "therealreal-designer", "therealreal-designers", "therealreal-listing", "therealreal-search", "therealreal-similar"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"therealreal-autocomplete": {"bodyParam": null, "bodyRequired": false, "id": "therealreal-autocomplete", "method": "GET", "params": [{"description": "Partial free-text query to get search-box suggestions for", "in": "query", "name": "term", "required": true, "type": "string", "x-example": "gucci"}], "path": "/therealreal/autocomplete", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "term", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "therealreal-categories": {"bodyParam": null, "bodyRequired": false, "id": "therealreal-categories", "method": "GET", "params": [], "path": "/therealreal/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "therealreal-category": {"bodyParam": null, "bodyRequired": false, "id": "therealreal-category", "method": "GET", "params": [{"description": "Category permalink path, from the categories endpoint's permalink field", "in": "query", "name": "path", "required": true, "type": "string", "x-example": "women/handbags"}, {"description": "Only return items currently marked down from their original price", "in": "query", "name": "on_sale", "type": "boolean"}, {"description": "Only return items currently available to purchase (excludes sold and waitlisted items)", "in": "query", "name": "available", "type": "boolean"}, {"description": "Result order. Default newest. A cursor only continues the sort it came from", "enum": ["newest", "lowest_price", "highest_price", "sold", "most_obsessed"], "in": "query", "name": "sort", "type": "string"}, {"description": "Opaque pagination cursor from a previous response's next_after. Omit for the first page", "in": "query", "name": "after", "type": "string"}], "path": "/therealreal/category", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "required": true, "type": "string"}, {"in": "query", "name": "on_sale", "type": "boolean"}, {"in": "query", "name": "available", "type": "boolean"}, {"enum": ["newest", "lowest_price", "highest_price", "sold", "most_obsessed"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "after", "type": "string"}], "security": ["ApiKeyAuth"]}, "therealreal-collection": {"bodyParam": null, "bodyRequired": false, "id": "therealreal-collection", "method": "GET", "params": [{"description": "Collection slug, from the collections endpoint's slug field", "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "on-sale-now"}, {"description": "Opaque pagination cursor from a previous response's next_after. Omit for the first page", "in": "query", "name": "after", "type": "string"}], "path": "/therealreal/collection", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slug", "required": true, "type": "string"}, {"in": "query", "name": "after", "type": "string"}], "security": ["ApiKeyAuth"]}, "therealreal-collections": {"bodyParam": null, "bodyRequired": false, "id": "therealreal-collections", "method": "GET", "params": [], "path": "/therealreal/collections", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "therealreal-conditions": {"bodyParam": null, "bodyRequired": false, "id": "therealreal-conditions", "method": "GET", "params": [], "path": "/therealreal/conditions", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "therealreal-designer": {"bodyParam": null, "bodyRequired": false, "id": "therealreal-designer", "method": "GET", "params": [{"description": "Designer slug, from the designers endpoint's slug field", "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "gucci"}, {"description": "Only return items currently marked down from their original price", "in": "query", "name": "on_sale", "type": "boolean"}, {"description": "Only return items currently available to purchase (excludes sold and waitlisted items)", "in": "query", "name": "available", "type": "boolean"}, {"description": "Result order. Default newest. A cursor only continues the sort it came from", "enum": ["newest", "lowest_price", "highest_price", "sold", "most_obsessed"], "in": "query", "name": "sort", "type": "string"}, {"description": "Opaque pagination cursor from a previous response's next_after. Omit for the first page", "in": "query", "name": "after", "type": "string"}], "path": "/therealreal/designer", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slug", "required": true, "type": "string"}, {"in": "query", "name": "on_sale", "type": "boolean"}, {"in": "query", "name": "available", "type": "boolean"}, {"enum": ["newest", "lowest_price", "highest_price", "sold", "most_obsessed"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "after", "type": "string"}], "security": ["ApiKeyAuth"]}, "therealreal-designers": {"bodyParam": null, "bodyRequired": false, "id": "therealreal-designers", "method": "GET", "params": [{"description": "Designer-directory department. One of: women, men, fine-jewelry, watches, art, home, kids. Defaults to women", "in": "query", "name": "category", "type": "string", "x-example": "women"}], "path": "/therealreal/designers", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "category", "type": "string"}], "security": ["ApiKeyAuth"]}, "therealreal-listing": {"bodyParam": null, "bodyRequired": false, "id": "therealreal-listing", "method": "GET", "params": [{"description": "Full product URL, as returned in a search/category/designer response's url field", "in": "query", "name": "url", "required": true, "type": "string", "x-example": "https://www.therealreal.com/products/women/handbags/crossbody-bags/chanel-denim-pearl-crush-wallet-on-chain-wdqhu"}], "path": "/therealreal/listing", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "url", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "therealreal-search": {"bodyParam": null, "bodyRequired": false, "id": "therealreal-search", "method": "GET", "params": [{"description": "Free-text keyword search", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "gucci bag"}, {"description": "Category (taxon) id, from the categories endpoint's id field", "in": "query", "name": "category_id", "type": "string", "x-example": "493"}, {"description": "Designer id, from the designers endpoint's id field", "in": "query", "name": "designer_id", "type": "string", "x-example": "127"}, {"description": "Condition grade id, from the conditions endpoint's id field", "in": "query", "name": "condition_id", "type": "string", "x-example": "20"}, {"description": "Minimum price in USD", "in": "query", "name": "price_from", "type": "number", "x-example": 100}, {"description": "Maximum price in USD", "in": "query", "name": "price_to", "type": "number", "x-example": 1000}, {"description": "Only return items currently marked down from their original price", "in": "query", "name": "on_sale", "type": "boolean"}, {"description": "Only return items currently available to purchase (excludes sold and waitlisted items)", "in": "query", "name": "available", "type": "boolean"}, {"description": "Result order. Default recommended. newest orders by listing recency. A cursor only continues the sort it came from", "enum": ["recommended", "newest", "lowest_price", "highest_price", "sold", "most_obsessed"], "in": "query", "name": "sort", "type": "string"}, {"description": "Opaque pagination cursor from a previous response's next_after. Omit for the first page", "in": "query", "name": "after", "type": "string"}], "path": "/therealreal/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"in": "query", "name": "category_id", "type": "string"}, {"in": "query", "name": "designer_id", "type": "string"}, {"in": "query", "name": "condition_id", "type": "string"}, {"in": "query", "name": "price_from", "type": "number"}, {"in": "query", "name": "price_to", "type": "number"}, {"in": "query", "name": "on_sale", "type": "boolean"}, {"in": "query", "name": "available", "type": "boolean"}, {"enum": ["recommended", "newest", "lowest_price", "highest_price", "sold", "most_obsessed"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "after", "type": "string"}], "security": ["ApiKeyAuth"]}, "therealreal-similar": {"bodyParam": null, "bodyRequired": false, "id": "therealreal-similar", "method": "GET", "params": [{"description": "The RealReal numeric product id, from a search/category/designer/listing/collection response's id field", "in": "query", "name": "product_id", "required": true, "type": "string", "x-example": "54388578"}], "path": "/therealreal/similar", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "product_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-therealreal-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function autocomplete(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("therealreal-autocomplete", $params, $responseType);
    }
    public function categories(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("therealreal-categories", $params, $responseType);
    }
    public function category(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("therealreal-category", $params, $responseType);
    }
    public function collection(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("therealreal-collection", $params, $responseType);
    }
    public function collections(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("therealreal-collections", $params, $responseType);
    }
    public function conditions(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("therealreal-conditions", $params, $responseType);
    }
    public function designer(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("therealreal-designer", $params, $responseType);
    }
    public function designers(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("therealreal-designers", $params, $responseType);
    }
    public function listing(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("therealreal-listing", $params, $responseType);
    }
    public function search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("therealreal-search", $params, $responseType);
    }
    public function similar(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("therealreal-similar", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
