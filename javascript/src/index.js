import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class TheRealRealClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-therealreal-js/0.1.0" });
    this["autocomplete"] = (...args) => this.request("therealreal-autocomplete", ...args);
    this["categories"] = (...args) => this.request("therealreal-categories", ...args);
    this["category"] = (...args) => this.request("therealreal-category", ...args);
    this["collection"] = (...args) => this.request("therealreal-collection", ...args);
    this["collections"] = (...args) => this.request("therealreal-collections", ...args);
    this["conditions"] = (...args) => this.request("therealreal-conditions", ...args);
    this["designer"] = (...args) => this.request("therealreal-designer", ...args);
    this["designers"] = (...args) => this.request("therealreal-designers", ...args);
    this["listing"] = (...args) => this.request("therealreal-listing", ...args);
    this["search"] = (...args) => this.request("therealreal-search", ...args);
    this["similar"] = (...args) => this.request("therealreal-similar", ...args);
  }
}

export { TheRealRealClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default TheRealRealClient;
