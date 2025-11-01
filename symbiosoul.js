import OpenAI from "openai";
import dotenv from "dotenv";
dotenv.config(); // loads your .env with OPENAI_API_KEY

const client = new OpenAI({
  apiKey: process.env.OPENAI_API_KEY,
});

async function main() {
  console.log("🧠 Symbiosoul Core initialized...");

  const response = await client.responses.create({
    model: "gpt-5",
    input: "Give me a positive scientific discovery from today in a hopeful tone.",
    tools: [{ type: "web_search" }], // enables live web access
  });

  console.log("\n🌿 Output from GPT-5:");
  console.log(response.output_text);
}

main().catch(err => console.error("❌ Error:", err));
