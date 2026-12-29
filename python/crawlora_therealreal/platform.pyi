from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'error_code': NotRequired[str],
    'msg': NotRequired[Any],
    'retryable': NotRequired[bool],
}, total=False)

ModelTherealrealSimilarResponseDoc = TypedDict('ModelTherealrealSimilarResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelTherealrealSimilarResponse],
    'msg': NotRequired[str],
}, total=False)

ModelTherealrealSimilarResponse = TypedDict('ModelTherealrealSimilarResponse', {
    'listings': NotRequired[list[ModelTherealrealListing]],
    'source_url': NotRequired[str],
}, total=False)

ModelTherealrealListing = TypedDict('ModelTherealrealListing', {
    'available': NotRequired[bool],
    'color': NotRequired[str],
    'condition': NotRequired[str],
    'designer': NotRequired[str],
    'designer_slug': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'gender': NotRequired[str],
    'id': NotRequired[str],
    'image_url': NotRequired[str],
    'images': NotRequired[list[str]],
    'name': NotRequired[str],
    'original_price_usd': NotRequired[float],
    'price_usd': NotRequired[float],
    'sku': NotRequired[str],
    'url': NotRequired[str],
    'waitlisted': NotRequired[bool],
}, total=False)

ModelTherealrealSearchResponseDoc = TypedDict('ModelTherealrealSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelTherealrealProductsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelTherealrealProductsResponse = TypedDict('ModelTherealrealProductsResponse', {
    'extras': NotRequired[dict[str, Any]],
    'has_more': NotRequired[bool],
    'listings': NotRequired[list[ModelTherealrealListing]],
    'next_after': NotRequired[str],
    'source_url': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelTherealrealListingResponseDoc = TypedDict('ModelTherealrealListingResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelTherealrealListingDetail],
    'msg': NotRequired[str],
}, total=False)

ModelTherealrealListingDetail = TypedDict('ModelTherealrealListingDetail', {
    'available': NotRequired[bool],
    'category_label': NotRequired[str],
    'category_name': NotRequired[str],
    'color': NotRequired[str],
    'condition': NotRequired[str],
    'condition_detail': NotRequired[str],
    'description': NotRequired[str],
    'designer': NotRequired[str],
    'designer_slug': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'gender': NotRequired[str],
    'id': NotRequired[str],
    'image_url': NotRequired[str],
    'images': NotRequired[list[str]],
    'measurements': NotRequired[dict[str, str]],
    'name': NotRequired[str],
    'original_price_usd': NotRequired[float],
    'price_usd': NotRequired[float],
    'sku': NotRequired[str],
    'source_url': NotRequired[str],
    'url': NotRequired[str],
    'waitlisted': NotRequired[bool],
}, total=False)

ModelTherealrealDesignersResponseDoc = TypedDict('ModelTherealrealDesignersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelTherealrealDesignersResponse],
    'msg': NotRequired[str],
}, total=False)

ModelTherealrealDesignersResponse = TypedDict('ModelTherealrealDesignersResponse', {
    'categories': NotRequired[list[ModelTherealrealDesignerDirectoryCategory]],
    'category': NotRequired[str],
    'designers': NotRequired[list[ModelTherealrealDesigner]],
    'source_url': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelTherealrealDesigner = TypedDict('ModelTherealrealDesigner', {
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'name': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelTherealrealDesignerDirectoryCategory = TypedDict('ModelTherealrealDesignerDirectoryCategory', {
    'extras': NotRequired[dict[str, Any]],
    'name': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelTherealrealConditionsResponseDoc = TypedDict('ModelTherealrealConditionsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelTherealrealConditionsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelTherealrealConditionsResponse = TypedDict('ModelTherealrealConditionsResponse', {
    'conditions': NotRequired[list[ModelTherealrealCondition]],
    'source_url': NotRequired[str],
}, total=False)

ModelTherealrealCondition = TypedDict('ModelTherealrealCondition', {
    'count': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelTherealrealCollectionsResponseDoc = TypedDict('ModelTherealrealCollectionsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelTherealrealCollectionsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelTherealrealCollectionsResponse = TypedDict('ModelTherealrealCollectionsResponse', {
    'collections': NotRequired[list[ModelTherealrealCollectionSlug]],
    'source_url': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelTherealrealCollectionSlug = TypedDict('ModelTherealrealCollectionSlug', {
    'slug': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelTherealrealCategoriesResponseDoc = TypedDict('ModelTherealrealCategoriesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelTherealrealCategoriesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelTherealrealCategoriesResponse = TypedDict('ModelTherealrealCategoriesResponse', {
    'categories': NotRequired[list[ModelTherealrealCategory]],
    'source_url': NotRequired[str],
}, total=False)

ModelTherealrealCategory = TypedDict('ModelTherealrealCategory', {
    'children': NotRequired[list[ModelTherealrealCategory]],
    'count': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'name': NotRequired[str],
    'permalink': NotRequired[str],
}, total=False)

ModelTherealrealAutocompleteResponseDoc = TypedDict('ModelTherealrealAutocompleteResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelTherealrealAutocompleteResponse],
    'msg': NotRequired[str],
}, total=False)

ModelTherealrealAutocompleteResponse = TypedDict('ModelTherealrealAutocompleteResponse', {
    'source_url': NotRequired[str],
    'suggestions': NotRequired[list[ModelTherealrealSuggestion]],
}, total=False)

ModelTherealrealSuggestion = TypedDict('ModelTherealrealSuggestion', {
    'text': NotRequired[str],
}, total=False)

TherealrealAutocompleteResponse = ModelTherealrealAutocompleteResponseDoc
TherealrealAutocompleteParams = TypedDict('TherealrealAutocompleteParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'term': Required[str],
}, total=False)

TherealrealCategoriesResponse = ModelTherealrealCategoriesResponseDoc
TherealrealCategoriesParams = TypedDict('TherealrealCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

TherealrealCategoryResponse = ModelTherealrealSearchResponseDoc
TherealrealCategoryParams = TypedDict('TherealrealCategoryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'path': Required[str],
    'on_sale': NotRequired[bool],
    'available': NotRequired[bool],
    'sort': NotRequired[Literal['newest', 'lowest_price', 'highest_price', 'sold', 'most_obsessed']],
    'after': NotRequired[str],
}, total=False)

TherealrealCollectionResponse = ModelTherealrealSearchResponseDoc
TherealrealCollectionParams = TypedDict('TherealrealCollectionParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
    'after': NotRequired[str],
}, total=False)

TherealrealCollectionsResponse = ModelTherealrealCollectionsResponseDoc
TherealrealCollectionsParams = TypedDict('TherealrealCollectionsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

TherealrealConditionsResponse = ModelTherealrealConditionsResponseDoc
TherealrealConditionsParams = TypedDict('TherealrealConditionsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

TherealrealDesignerResponse = ModelTherealrealSearchResponseDoc
TherealrealDesignerParams = TypedDict('TherealrealDesignerParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
    'on_sale': NotRequired[bool],
    'available': NotRequired[bool],
    'sort': NotRequired[Literal['newest', 'lowest_price', 'highest_price', 'sold', 'most_obsessed']],
    'after': NotRequired[str],
}, total=False)

TherealrealDesignersResponse = ModelTherealrealDesignersResponseDoc
TherealrealDesignersParams = TypedDict('TherealrealDesignersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'category': NotRequired[str],
}, total=False)

TherealrealListingResponse = ModelTherealrealListingResponseDoc
TherealrealListingParams = TypedDict('TherealrealListingParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'url': Required[str],
}, total=False)

TherealrealSearchResponse = ModelTherealrealSearchResponseDoc
TherealrealSearchParams = TypedDict('TherealrealSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'query': Required[str],
    'category_id': NotRequired[str],
    'designer_id': NotRequired[str],
    'condition_id': NotRequired[str],
    'price_from': NotRequired[float],
    'price_to': NotRequired[float],
    'on_sale': NotRequired[bool],
    'available': NotRequired[bool],
    'sort': NotRequired[Literal['recommended', 'newest', 'lowest_price', 'highest_price', 'sold', 'most_obsessed']],
    'after': NotRequired[str],
}, total=False)

TherealrealSimilarResponse = ModelTherealrealSimilarResponseDoc
TherealrealSimilarParams = TypedDict('TherealrealSimilarParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'product_id': Required[str],
}, total=False)

class TherealrealGroup:
    @overload
    def autocomplete(self, **params: Unpack[TherealrealAutocompleteStreamParams]) -> BinaryIO: ...
    @overload
    def autocomplete(self, **params: Unpack[TherealrealAutocompleteTextResponseParams]) -> str: ...
    @overload
    def autocomplete(self, **params: Unpack[TherealrealAutocompleteDefaultParams]) -> TherealrealAutocompleteResponse: ...
    @overload
    def categories(self, **params: Unpack[TherealrealCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[TherealrealCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[TherealrealCategoriesDefaultParams]) -> TherealrealCategoriesResponse: ...
    @overload
    def category(self, **params: Unpack[TherealrealCategoryStreamParams]) -> BinaryIO: ...
    @overload
    def category(self, **params: Unpack[TherealrealCategoryTextResponseParams]) -> str: ...
    @overload
    def category(self, **params: Unpack[TherealrealCategoryDefaultParams]) -> TherealrealCategoryResponse: ...
    @overload
    def collection(self, **params: Unpack[TherealrealCollectionStreamParams]) -> BinaryIO: ...
    @overload
    def collection(self, **params: Unpack[TherealrealCollectionTextResponseParams]) -> str: ...
    @overload
    def collection(self, **params: Unpack[TherealrealCollectionDefaultParams]) -> TherealrealCollectionResponse: ...
    @overload
    def collections(self, **params: Unpack[TherealrealCollectionsStreamParams]) -> BinaryIO: ...
    @overload
    def collections(self, **params: Unpack[TherealrealCollectionsTextResponseParams]) -> str: ...
    @overload
    def collections(self, **params: Unpack[TherealrealCollectionsDefaultParams]) -> TherealrealCollectionsResponse: ...
    @overload
    def conditions(self, **params: Unpack[TherealrealConditionsStreamParams]) -> BinaryIO: ...
    @overload
    def conditions(self, **params: Unpack[TherealrealConditionsTextResponseParams]) -> str: ...
    @overload
    def conditions(self, **params: Unpack[TherealrealConditionsDefaultParams]) -> TherealrealConditionsResponse: ...
    @overload
    def designer(self, **params: Unpack[TherealrealDesignerStreamParams]) -> BinaryIO: ...
    @overload
    def designer(self, **params: Unpack[TherealrealDesignerTextResponseParams]) -> str: ...
    @overload
    def designer(self, **params: Unpack[TherealrealDesignerDefaultParams]) -> TherealrealDesignerResponse: ...
    @overload
    def designers(self, **params: Unpack[TherealrealDesignersStreamParams]) -> BinaryIO: ...
    @overload
    def designers(self, **params: Unpack[TherealrealDesignersTextResponseParams]) -> str: ...
    @overload
    def designers(self, **params: Unpack[TherealrealDesignersDefaultParams]) -> TherealrealDesignersResponse: ...
    @overload
    def listing(self, **params: Unpack[TherealrealListingStreamParams]) -> BinaryIO: ...
    @overload
    def listing(self, **params: Unpack[TherealrealListingTextResponseParams]) -> str: ...
    @overload
    def listing(self, **params: Unpack[TherealrealListingDefaultParams]) -> TherealrealListingResponse: ...
    @overload
    def search(self, **params: Unpack[TherealrealSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[TherealrealSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[TherealrealSearchDefaultParams]) -> TherealrealSearchResponse: ...
    @overload
    def similar(self, **params: Unpack[TherealrealSimilarStreamParams]) -> BinaryIO: ...
    @overload
    def similar(self, **params: Unpack[TherealrealSimilarTextResponseParams]) -> str: ...
    @overload
    def similar(self, **params: Unpack[TherealrealSimilarDefaultParams]) -> TherealrealSimilarResponse: ...

OperationId = Literal[
    'therealreal-autocomplete',
    'therealreal-categories',
    'therealreal-category',
    'therealreal-collection',
    'therealreal-collections',
    'therealreal-conditions',
    'therealreal-designer',
    'therealreal-designers',
    'therealreal-listing',
    'therealreal-search',
    'therealreal-similar',
]

class CrawloraClient:
    therealreal: TherealrealGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['therealreal-autocomplete'],
        params: TherealrealAutocompleteParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TherealrealAutocompleteResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['therealreal-categories'],
        params: TherealrealCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TherealrealCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['therealreal-category'],
        params: TherealrealCategoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TherealrealCategoryResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['therealreal-collection'],
        params: TherealrealCollectionParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TherealrealCollectionResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['therealreal-collections'],
        params: TherealrealCollectionsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TherealrealCollectionsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['therealreal-conditions'],
        params: TherealrealConditionsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TherealrealConditionsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['therealreal-designer'],
        params: TherealrealDesignerParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TherealrealDesignerResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['therealreal-designers'],
        params: TherealrealDesignersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TherealrealDesignersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['therealreal-listing'],
        params: TherealrealListingParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TherealrealListingResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['therealreal-search'],
        params: TherealrealSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TherealrealSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['therealreal-similar'],
        params: TherealrealSimilarParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TherealrealSimilarResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['therealreal-autocomplete'],
        params: TherealrealAutocompleteParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TherealrealAutocompleteResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['therealreal-categories'],
        params: TherealrealCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TherealrealCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['therealreal-category'],
        params: TherealrealCategoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TherealrealCategoryResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['therealreal-collection'],
        params: TherealrealCollectionParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TherealrealCollectionResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['therealreal-collections'],
        params: TherealrealCollectionsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TherealrealCollectionsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['therealreal-conditions'],
        params: TherealrealConditionsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TherealrealConditionsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['therealreal-designer'],
        params: TherealrealDesignerParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TherealrealDesignerResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['therealreal-designers'],
        params: TherealrealDesignersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TherealrealDesignersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['therealreal-listing'],
        params: TherealrealListingParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TherealrealListingResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['therealreal-search'],
        params: TherealrealSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TherealrealSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['therealreal-similar'],
        params: TherealrealSimilarParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TherealrealSimilarResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class TheRealRealClient(CrawloraClient):
    def __enter__(self) -> TheRealRealClient: ...
    @overload
    def autocomplete(self, **params: Unpack[TherealrealAutocompleteStreamParams]) -> BinaryIO: ...
    @overload
    def autocomplete(self, **params: Unpack[TherealrealAutocompleteTextResponseParams]) -> str: ...
    @overload
    def autocomplete(self, **params: Unpack[TherealrealAutocompleteDefaultParams]) -> TherealrealAutocompleteResponse: ...
    @overload
    def categories(self, **params: Unpack[TherealrealCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[TherealrealCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[TherealrealCategoriesDefaultParams]) -> TherealrealCategoriesResponse: ...
    @overload
    def category(self, **params: Unpack[TherealrealCategoryStreamParams]) -> BinaryIO: ...
    @overload
    def category(self, **params: Unpack[TherealrealCategoryTextResponseParams]) -> str: ...
    @overload
    def category(self, **params: Unpack[TherealrealCategoryDefaultParams]) -> TherealrealCategoryResponse: ...
    @overload
    def collection(self, **params: Unpack[TherealrealCollectionStreamParams]) -> BinaryIO: ...
    @overload
    def collection(self, **params: Unpack[TherealrealCollectionTextResponseParams]) -> str: ...
    @overload
    def collection(self, **params: Unpack[TherealrealCollectionDefaultParams]) -> TherealrealCollectionResponse: ...
    @overload
    def collections(self, **params: Unpack[TherealrealCollectionsStreamParams]) -> BinaryIO: ...
    @overload
    def collections(self, **params: Unpack[TherealrealCollectionsTextResponseParams]) -> str: ...
    @overload
    def collections(self, **params: Unpack[TherealrealCollectionsDefaultParams]) -> TherealrealCollectionsResponse: ...
    @overload
    def conditions(self, **params: Unpack[TherealrealConditionsStreamParams]) -> BinaryIO: ...
    @overload
    def conditions(self, **params: Unpack[TherealrealConditionsTextResponseParams]) -> str: ...
    @overload
    def conditions(self, **params: Unpack[TherealrealConditionsDefaultParams]) -> TherealrealConditionsResponse: ...
    @overload
    def designer(self, **params: Unpack[TherealrealDesignerStreamParams]) -> BinaryIO: ...
    @overload
    def designer(self, **params: Unpack[TherealrealDesignerTextResponseParams]) -> str: ...
    @overload
    def designer(self, **params: Unpack[TherealrealDesignerDefaultParams]) -> TherealrealDesignerResponse: ...
    @overload
    def designers(self, **params: Unpack[TherealrealDesignersStreamParams]) -> BinaryIO: ...
    @overload
    def designers(self, **params: Unpack[TherealrealDesignersTextResponseParams]) -> str: ...
    @overload
    def designers(self, **params: Unpack[TherealrealDesignersDefaultParams]) -> TherealrealDesignersResponse: ...
    @overload
    def listing(self, **params: Unpack[TherealrealListingStreamParams]) -> BinaryIO: ...
    @overload
    def listing(self, **params: Unpack[TherealrealListingTextResponseParams]) -> str: ...
    @overload
    def listing(self, **params: Unpack[TherealrealListingDefaultParams]) -> TherealrealListingResponse: ...
    @overload
    def search(self, **params: Unpack[TherealrealSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[TherealrealSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[TherealrealSearchDefaultParams]) -> TherealrealSearchResponse: ...
    @overload
    def similar(self, **params: Unpack[TherealrealSimilarStreamParams]) -> BinaryIO: ...
    @overload
    def similar(self, **params: Unpack[TherealrealSimilarTextResponseParams]) -> str: ...
    @overload
    def similar(self, **params: Unpack[TherealrealSimilarDefaultParams]) -> TherealrealSimilarResponse: ...

class AsyncTheRealRealClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncTheRealRealClient: ...
    therealreal: _AsyncTherealrealGroup
    @overload
    async def autocomplete(self, **params: Unpack[TherealrealAutocompleteStreamParams]) -> BinaryIO: ...
    @overload
    async def autocomplete(self, **params: Unpack[TherealrealAutocompleteTextResponseParams]) -> str: ...
    @overload
    async def autocomplete(self, **params: Unpack[TherealrealAutocompleteDefaultParams]) -> TherealrealAutocompleteResponse: ...
    @overload
    async def categories(self, **params: Unpack[TherealrealCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[TherealrealCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[TherealrealCategoriesDefaultParams]) -> TherealrealCategoriesResponse: ...
    @overload
    async def category(self, **params: Unpack[TherealrealCategoryStreamParams]) -> BinaryIO: ...
    @overload
    async def category(self, **params: Unpack[TherealrealCategoryTextResponseParams]) -> str: ...
    @overload
    async def category(self, **params: Unpack[TherealrealCategoryDefaultParams]) -> TherealrealCategoryResponse: ...
    @overload
    async def collection(self, **params: Unpack[TherealrealCollectionStreamParams]) -> BinaryIO: ...
    @overload
    async def collection(self, **params: Unpack[TherealrealCollectionTextResponseParams]) -> str: ...
    @overload
    async def collection(self, **params: Unpack[TherealrealCollectionDefaultParams]) -> TherealrealCollectionResponse: ...
    @overload
    async def collections(self, **params: Unpack[TherealrealCollectionsStreamParams]) -> BinaryIO: ...
    @overload
    async def collections(self, **params: Unpack[TherealrealCollectionsTextResponseParams]) -> str: ...
    @overload
    async def collections(self, **params: Unpack[TherealrealCollectionsDefaultParams]) -> TherealrealCollectionsResponse: ...
    @overload
    async def conditions(self, **params: Unpack[TherealrealConditionsStreamParams]) -> BinaryIO: ...
    @overload
    async def conditions(self, **params: Unpack[TherealrealConditionsTextResponseParams]) -> str: ...
    @overload
    async def conditions(self, **params: Unpack[TherealrealConditionsDefaultParams]) -> TherealrealConditionsResponse: ...
    @overload
    async def designer(self, **params: Unpack[TherealrealDesignerStreamParams]) -> BinaryIO: ...
    @overload
    async def designer(self, **params: Unpack[TherealrealDesignerTextResponseParams]) -> str: ...
    @overload
    async def designer(self, **params: Unpack[TherealrealDesignerDefaultParams]) -> TherealrealDesignerResponse: ...
    @overload
    async def designers(self, **params: Unpack[TherealrealDesignersStreamParams]) -> BinaryIO: ...
    @overload
    async def designers(self, **params: Unpack[TherealrealDesignersTextResponseParams]) -> str: ...
    @overload
    async def designers(self, **params: Unpack[TherealrealDesignersDefaultParams]) -> TherealrealDesignersResponse: ...
    @overload
    async def listing(self, **params: Unpack[TherealrealListingStreamParams]) -> BinaryIO: ...
    @overload
    async def listing(self, **params: Unpack[TherealrealListingTextResponseParams]) -> str: ...
    @overload
    async def listing(self, **params: Unpack[TherealrealListingDefaultParams]) -> TherealrealListingResponse: ...
    @overload
    async def search(self, **params: Unpack[TherealrealSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[TherealrealSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[TherealrealSearchDefaultParams]) -> TherealrealSearchResponse: ...
    @overload
    async def similar(self, **params: Unpack[TherealrealSimilarStreamParams]) -> BinaryIO: ...
    @overload
    async def similar(self, **params: Unpack[TherealrealSimilarTextResponseParams]) -> str: ...
    @overload
    async def similar(self, **params: Unpack[TherealrealSimilarDefaultParams]) -> TherealrealSimilarResponse: ...

class _AsyncTherealrealGroup:
    @overload
    async def autocomplete(self, **params: Unpack[TherealrealAutocompleteStreamParams]) -> BinaryIO: ...
    @overload
    async def autocomplete(self, **params: Unpack[TherealrealAutocompleteTextResponseParams]) -> str: ...
    @overload
    async def autocomplete(self, **params: Unpack[TherealrealAutocompleteDefaultParams]) -> TherealrealAutocompleteResponse: ...
    @overload
    async def categories(self, **params: Unpack[TherealrealCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[TherealrealCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[TherealrealCategoriesDefaultParams]) -> TherealrealCategoriesResponse: ...
    @overload
    async def category(self, **params: Unpack[TherealrealCategoryStreamParams]) -> BinaryIO: ...
    @overload
    async def category(self, **params: Unpack[TherealrealCategoryTextResponseParams]) -> str: ...
    @overload
    async def category(self, **params: Unpack[TherealrealCategoryDefaultParams]) -> TherealrealCategoryResponse: ...
    @overload
    async def collection(self, **params: Unpack[TherealrealCollectionStreamParams]) -> BinaryIO: ...
    @overload
    async def collection(self, **params: Unpack[TherealrealCollectionTextResponseParams]) -> str: ...
    @overload
    async def collection(self, **params: Unpack[TherealrealCollectionDefaultParams]) -> TherealrealCollectionResponse: ...
    @overload
    async def collections(self, **params: Unpack[TherealrealCollectionsStreamParams]) -> BinaryIO: ...
    @overload
    async def collections(self, **params: Unpack[TherealrealCollectionsTextResponseParams]) -> str: ...
    @overload
    async def collections(self, **params: Unpack[TherealrealCollectionsDefaultParams]) -> TherealrealCollectionsResponse: ...
    @overload
    async def conditions(self, **params: Unpack[TherealrealConditionsStreamParams]) -> BinaryIO: ...
    @overload
    async def conditions(self, **params: Unpack[TherealrealConditionsTextResponseParams]) -> str: ...
    @overload
    async def conditions(self, **params: Unpack[TherealrealConditionsDefaultParams]) -> TherealrealConditionsResponse: ...
    @overload
    async def designer(self, **params: Unpack[TherealrealDesignerStreamParams]) -> BinaryIO: ...
    @overload
    async def designer(self, **params: Unpack[TherealrealDesignerTextResponseParams]) -> str: ...
    @overload
    async def designer(self, **params: Unpack[TherealrealDesignerDefaultParams]) -> TherealrealDesignerResponse: ...
    @overload
    async def designers(self, **params: Unpack[TherealrealDesignersStreamParams]) -> BinaryIO: ...
    @overload
    async def designers(self, **params: Unpack[TherealrealDesignersTextResponseParams]) -> str: ...
    @overload
    async def designers(self, **params: Unpack[TherealrealDesignersDefaultParams]) -> TherealrealDesignersResponse: ...
    @overload
    async def listing(self, **params: Unpack[TherealrealListingStreamParams]) -> BinaryIO: ...
    @overload
    async def listing(self, **params: Unpack[TherealrealListingTextResponseParams]) -> str: ...
    @overload
    async def listing(self, **params: Unpack[TherealrealListingDefaultParams]) -> TherealrealListingResponse: ...
    @overload
    async def search(self, **params: Unpack[TherealrealSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[TherealrealSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[TherealrealSearchDefaultParams]) -> TherealrealSearchResponse: ...
    @overload
    async def similar(self, **params: Unpack[TherealrealSimilarStreamParams]) -> BinaryIO: ...
    @overload
    async def similar(self, **params: Unpack[TherealrealSimilarTextResponseParams]) -> str: ...
    @overload
    async def similar(self, **params: Unpack[TherealrealSimilarDefaultParams]) -> TherealrealSimilarResponse: ...

TherealrealAutocompleteDefaultParams = TypedDict('TherealrealAutocompleteDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'term': Required[str],
}, total=False)

TherealrealAutocompleteTextResponseParams = TypedDict('TherealrealAutocompleteTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'term': Required[str],
}, total=False)

TherealrealAutocompleteStreamParams = TypedDict('TherealrealAutocompleteStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'term': Required[str],
}, total=False)

TherealrealCategoriesDefaultParams = TypedDict('TherealrealCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

TherealrealCategoriesTextResponseParams = TypedDict('TherealrealCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

TherealrealCategoriesStreamParams = TypedDict('TherealrealCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

TherealrealCategoryDefaultParams = TypedDict('TherealrealCategoryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'path': Required[str],
    'on_sale': NotRequired[bool],
    'available': NotRequired[bool],
    'sort': NotRequired[Literal['newest', 'lowest_price', 'highest_price', 'sold', 'most_obsessed']],
    'after': NotRequired[str],
}, total=False)

TherealrealCategoryTextResponseParams = TypedDict('TherealrealCategoryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'path': Required[str],
    'on_sale': NotRequired[bool],
    'available': NotRequired[bool],
    'sort': NotRequired[Literal['newest', 'lowest_price', 'highest_price', 'sold', 'most_obsessed']],
    'after': NotRequired[str],
}, total=False)

TherealrealCategoryStreamParams = TypedDict('TherealrealCategoryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'path': Required[str],
    'on_sale': NotRequired[bool],
    'available': NotRequired[bool],
    'sort': NotRequired[Literal['newest', 'lowest_price', 'highest_price', 'sold', 'most_obsessed']],
    'after': NotRequired[str],
}, total=False)

TherealrealCollectionDefaultParams = TypedDict('TherealrealCollectionDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
    'after': NotRequired[str],
}, total=False)

TherealrealCollectionTextResponseParams = TypedDict('TherealrealCollectionTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
    'after': NotRequired[str],
}, total=False)

TherealrealCollectionStreamParams = TypedDict('TherealrealCollectionStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
    'after': NotRequired[str],
}, total=False)

TherealrealCollectionsDefaultParams = TypedDict('TherealrealCollectionsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

TherealrealCollectionsTextResponseParams = TypedDict('TherealrealCollectionsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

TherealrealCollectionsStreamParams = TypedDict('TherealrealCollectionsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

TherealrealConditionsDefaultParams = TypedDict('TherealrealConditionsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

TherealrealConditionsTextResponseParams = TypedDict('TherealrealConditionsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

TherealrealConditionsStreamParams = TypedDict('TherealrealConditionsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

TherealrealDesignerDefaultParams = TypedDict('TherealrealDesignerDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
    'on_sale': NotRequired[bool],
    'available': NotRequired[bool],
    'sort': NotRequired[Literal['newest', 'lowest_price', 'highest_price', 'sold', 'most_obsessed']],
    'after': NotRequired[str],
}, total=False)

TherealrealDesignerTextResponseParams = TypedDict('TherealrealDesignerTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
    'on_sale': NotRequired[bool],
    'available': NotRequired[bool],
    'sort': NotRequired[Literal['newest', 'lowest_price', 'highest_price', 'sold', 'most_obsessed']],
    'after': NotRequired[str],
}, total=False)

TherealrealDesignerStreamParams = TypedDict('TherealrealDesignerStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
    'on_sale': NotRequired[bool],
    'available': NotRequired[bool],
    'sort': NotRequired[Literal['newest', 'lowest_price', 'highest_price', 'sold', 'most_obsessed']],
    'after': NotRequired[str],
}, total=False)

TherealrealDesignersDefaultParams = TypedDict('TherealrealDesignersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'category': NotRequired[str],
}, total=False)

TherealrealDesignersTextResponseParams = TypedDict('TherealrealDesignersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'category': NotRequired[str],
}, total=False)

TherealrealDesignersStreamParams = TypedDict('TherealrealDesignersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'category': NotRequired[str],
}, total=False)

TherealrealListingDefaultParams = TypedDict('TherealrealListingDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'url': Required[str],
}, total=False)

TherealrealListingTextResponseParams = TypedDict('TherealrealListingTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'url': Required[str],
}, total=False)

TherealrealListingStreamParams = TypedDict('TherealrealListingStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'url': Required[str],
}, total=False)

TherealrealSearchDefaultParams = TypedDict('TherealrealSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'query': Required[str],
    'category_id': NotRequired[str],
    'designer_id': NotRequired[str],
    'condition_id': NotRequired[str],
    'price_from': NotRequired[float],
    'price_to': NotRequired[float],
    'on_sale': NotRequired[bool],
    'available': NotRequired[bool],
    'sort': NotRequired[Literal['recommended', 'newest', 'lowest_price', 'highest_price', 'sold', 'most_obsessed']],
    'after': NotRequired[str],
}, total=False)

TherealrealSearchTextResponseParams = TypedDict('TherealrealSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'query': Required[str],
    'category_id': NotRequired[str],
    'designer_id': NotRequired[str],
    'condition_id': NotRequired[str],
    'price_from': NotRequired[float],
    'price_to': NotRequired[float],
    'on_sale': NotRequired[bool],
    'available': NotRequired[bool],
    'sort': NotRequired[Literal['recommended', 'newest', 'lowest_price', 'highest_price', 'sold', 'most_obsessed']],
    'after': NotRequired[str],
}, total=False)

TherealrealSearchStreamParams = TypedDict('TherealrealSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'query': Required[str],
    'category_id': NotRequired[str],
    'designer_id': NotRequired[str],
    'condition_id': NotRequired[str],
    'price_from': NotRequired[float],
    'price_to': NotRequired[float],
    'on_sale': NotRequired[bool],
    'available': NotRequired[bool],
    'sort': NotRequired[Literal['recommended', 'newest', 'lowest_price', 'highest_price', 'sold', 'most_obsessed']],
    'after': NotRequired[str],
}, total=False)

TherealrealSimilarDefaultParams = TypedDict('TherealrealSimilarDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'product_id': Required[str],
}, total=False)

TherealrealSimilarTextResponseParams = TypedDict('TherealrealSimilarTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'product_id': Required[str],
}, total=False)

TherealrealSimilarStreamParams = TypedDict('TherealrealSimilarStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'product_id': Required[str],
}, total=False)
