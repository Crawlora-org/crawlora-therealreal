import { TheRealRealClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new TheRealRealClient({ apiKey });

  const categories = await client.categories({  });
  console.log("categories", categories);
  const search = await client.search({ query: "gucci bag" });
  console.log("search", search);
