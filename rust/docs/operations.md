# Crawlora The RealReal Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `11`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| therealreal | `therealreal.autocomplete` | `therealreal-autocomplete` | `GET /therealreal/autocomplete` | `term` (query String required) | `ApiKeyAuth` | `TherealrealAutocompleteResponse` |  |
| therealreal | `therealreal.categories` | `therealreal-categories` | `GET /therealreal/categories` | none | `ApiKeyAuth` | `TherealrealCategoriesResponse` |  |
| therealreal | `therealreal.category` | `therealreal-category` | `GET /therealreal/category` | `path` (query String required)<br>`on_sale` (query bool)<br>`available` (query bool)<br>`sort` (query String enum{newest, lowest_price, highest_price, sold, most_obsessed})<br>`after` (query String) | `ApiKeyAuth` | `TherealrealCategoryResponse` |  |
| therealreal | `therealreal.collection` | `therealreal-collection` | `GET /therealreal/collection` | `slug` (query String required)<br>`after` (query String) | `ApiKeyAuth` | `TherealrealCollectionResponse` |  |
| therealreal | `therealreal.collections` | `therealreal-collections` | `GET /therealreal/collections` | none | `ApiKeyAuth` | `TherealrealCollectionsResponse` |  |
| therealreal | `therealreal.conditions` | `therealreal-conditions` | `GET /therealreal/conditions` | none | `ApiKeyAuth` | `TherealrealConditionsResponse` |  |
| therealreal | `therealreal.designer` | `therealreal-designer` | `GET /therealreal/designer` | `slug` (query String required)<br>`on_sale` (query bool)<br>`available` (query bool)<br>`sort` (query String enum{newest, lowest_price, highest_price, sold, most_obsessed})<br>`after` (query String) | `ApiKeyAuth` | `TherealrealDesignerResponse` |  |
| therealreal | `therealreal.designers` | `therealreal-designers` | `GET /therealreal/designers` | `category` (query String) | `ApiKeyAuth` | `TherealrealDesignersResponse` |  |
| therealreal | `therealreal.listing` | `therealreal-listing` | `GET /therealreal/listing` | `url` (query String required) | `ApiKeyAuth` | `TherealrealListingResponse` |  |
| therealreal | `therealreal.search` | `therealreal-search` | `GET /therealreal/search` | `query` (query String required)<br>`category_id` (query String)<br>`designer_id` (query String)<br>`condition_id` (query String)<br>`price_from` (query f64)<br>`price_to` (query f64)<br>`on_sale` (query bool)<br>`available` (query bool)<br>`sort` (query String enum{recommended, newest, lowest_price, highest_price, sold, most_obsessed})<br>`after` (query String) | `ApiKeyAuth` | `TherealrealSearchResponse` |  |
| therealreal | `therealreal.similar` | `therealreal-similar` | `GET /therealreal/similar` | `product_id` (query String required) | `ApiKeyAuth` | `TherealrealSimilarResponse` |  |
