# Crawlora The RealReal JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `11`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| therealreal | `therealreal.autocomplete` | `therealreal-autocomplete` | `GET /therealreal/autocomplete` | `term` (query string required) | `ApiKeyAuth` | `TherealrealAutocompleteResponse` |  |
| therealreal | `therealreal.categories` | `therealreal-categories` | `GET /therealreal/categories` | none | `ApiKeyAuth` | `TherealrealCategoriesResponse` |  |
| therealreal | `therealreal.category` | `therealreal-category` | `GET /therealreal/category` | `path` (query string required)<br>`on_sale` (query boolean)<br>`available` (query boolean)<br>`sort` (query "newest" \| "lowest_price" \| "highest_price" \| "sold" \| "most_obsessed")<br>`after` (query string) | `ApiKeyAuth` | `TherealrealCategoryResponse` |  |
| therealreal | `therealreal.collection` | `therealreal-collection` | `GET /therealreal/collection` | `slug` (query string required)<br>`after` (query string) | `ApiKeyAuth` | `TherealrealCollectionResponse` |  |
| therealreal | `therealreal.collections` | `therealreal-collections` | `GET /therealreal/collections` | none | `ApiKeyAuth` | `TherealrealCollectionsResponse` |  |
| therealreal | `therealreal.conditions` | `therealreal-conditions` | `GET /therealreal/conditions` | none | `ApiKeyAuth` | `TherealrealConditionsResponse` |  |
| therealreal | `therealreal.designer` | `therealreal-designer` | `GET /therealreal/designer` | `slug` (query string required)<br>`on_sale` (query boolean)<br>`available` (query boolean)<br>`sort` (query "newest" \| "lowest_price" \| "highest_price" \| "sold" \| "most_obsessed")<br>`after` (query string) | `ApiKeyAuth` | `TherealrealDesignerResponse` |  |
| therealreal | `therealreal.designers` | `therealreal-designers` | `GET /therealreal/designers` | `category` (query string) | `ApiKeyAuth` | `TherealrealDesignersResponse` |  |
| therealreal | `therealreal.listing` | `therealreal-listing` | `GET /therealreal/listing` | `url` (query string required) | `ApiKeyAuth` | `TherealrealListingResponse` |  |
| therealreal | `therealreal.search` | `therealreal-search` | `GET /therealreal/search` | `query` (query string required)<br>`category_id` (query string)<br>`designer_id` (query string)<br>`condition_id` (query string)<br>`price_from` (query number)<br>`price_to` (query number)<br>`on_sale` (query boolean)<br>`available` (query boolean)<br>`sort` (query "recommended" \| "newest" \| "lowest_price" \| "highest_price" \| "sold" \| "most_obsessed")<br>`after` (query string) | `ApiKeyAuth` | `TherealrealSearchResponse` |  |
| therealreal | `therealreal.similar` | `therealreal-similar` | `GET /therealreal/similar` | `product_id` (query string required) | `ApiKeyAuth` | `TherealrealSimilarResponse` |  |
