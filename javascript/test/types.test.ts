import { TheRealRealClient } from "../src/index.js";

const client = new TheRealRealClient({ apiKey: "test-key" });
void client.autocomplete({"term": "sample"});
void client.request("therealreal-autocomplete", {"term": "sample"});
const streamResponse: Promise<Response> = client.request("therealreal-autocomplete", {"term": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("therealreal-autocomplete", {"term": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.autocomplete({"term": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("therealreal-autocomplete", {"term": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("therealreal-autocomplete", {"term": "sample"}, { responseType: "text" });
void rawText;


void client.categories();
void client.request("therealreal-categories");
// @ts-expect-error The selected operation requires its documented params.
void client.autocomplete();
