import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class TheRealRealClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  autocomplete(params: OperationParamsMap["therealreal-autocomplete"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  categories(params?: OperationParamsMap["therealreal-categories"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  category(params: OperationParamsMap["therealreal-category"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  collection(params: OperationParamsMap["therealreal-collection"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  collections(params?: OperationParamsMap["therealreal-collections"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  conditions(params?: OperationParamsMap["therealreal-conditions"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  designer(params: OperationParamsMap["therealreal-designer"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  designers(params?: OperationParamsMap["therealreal-designers"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  listing(params: OperationParamsMap["therealreal-listing"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  search(params: OperationParamsMap["therealreal-search"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  similar(params: OperationParamsMap["therealreal-similar"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  autocomplete(params: OperationParamsMap["therealreal-autocomplete"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  categories(params?: OperationParamsMap["therealreal-categories"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  category(params: OperationParamsMap["therealreal-category"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  collection(params: OperationParamsMap["therealreal-collection"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  collections(params?: OperationParamsMap["therealreal-collections"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  conditions(params?: OperationParamsMap["therealreal-conditions"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  designer(params: OperationParamsMap["therealreal-designer"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  designers(params?: OperationParamsMap["therealreal-designers"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  listing(params: OperationParamsMap["therealreal-listing"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  search(params: OperationParamsMap["therealreal-search"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  similar(params: OperationParamsMap["therealreal-similar"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  autocomplete(...args: OperationRequestArgs<"therealreal-autocomplete">): Promise<OperationResponseMap["therealreal-autocomplete"]>;
  categories(...args: OperationRequestArgs<"therealreal-categories">): Promise<OperationResponseMap["therealreal-categories"]>;
  category(...args: OperationRequestArgs<"therealreal-category">): Promise<OperationResponseMap["therealreal-category"]>;
  collection(...args: OperationRequestArgs<"therealreal-collection">): Promise<OperationResponseMap["therealreal-collection"]>;
  collections(...args: OperationRequestArgs<"therealreal-collections">): Promise<OperationResponseMap["therealreal-collections"]>;
  conditions(...args: OperationRequestArgs<"therealreal-conditions">): Promise<OperationResponseMap["therealreal-conditions"]>;
  designer(...args: OperationRequestArgs<"therealreal-designer">): Promise<OperationResponseMap["therealreal-designer"]>;
  designers(...args: OperationRequestArgs<"therealreal-designers">): Promise<OperationResponseMap["therealreal-designers"]>;
  listing(...args: OperationRequestArgs<"therealreal-listing">): Promise<OperationResponseMap["therealreal-listing"]>;
  search(...args: OperationRequestArgs<"therealreal-search">): Promise<OperationResponseMap["therealreal-search"]>;
  similar(...args: OperationRequestArgs<"therealreal-similar">): Promise<OperationResponseMap["therealreal-similar"]>;
}
export { TheRealRealClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default TheRealRealClient;
