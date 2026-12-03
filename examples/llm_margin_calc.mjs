#!/usr/bin/env node
/**
 * llm_margin_calc.mjs — Quick CLI AI SaaS per-seat gross margin calculator
 * Companion CLI utility from MarginKit (https://marginkit.meloza.app)
 */
const args = Object.fromEntries(
  process.argv.slice(2).reduce((acc, cur, idx, arr) => {
    if (cur.startsWith("--")) acc.push([cur.slice(2), Number(arr[idx + 1] ?? 0)]);
    return acc;
  }, [])
);

const price = args.price || 29;
const inM = args["input-m"] || 2.0;   // Million input tokens / user / mo
const outM = args["output-m"] || 0.6; // Million output tokens / user / mo
const inRate = args["in-rate"] || 3.0;   // $/1M input (e.g. Sonnet class)
const outRate = args["out-rate"] || 15.0; // $/1M output

const payFee = price * 0.039 + 0.4;
const llmCost = inM * inRate + outM * outRate;
const net = price - payFee - llmCost;
const marginPct = ((net / price) * 100).toFixed(1);

console.log(`Plan Price:        $${price.toFixed(2)}/mo`);
console.log(`Payment Fee (~MoR): -$${payFee.toFixed(2)}`);
console.log(`LLM Token Cost:     -$${llmCost.toFixed(2)} (${inM}M in @ $${inRate}, ${outM}M out @ $${outRate})`);
console.log(`Net Profit / User:  $${net.toFixed(2)} (${marginPct}% gross margin)`);
console.log(`Full 60-model & gateway matrix: https://marginkit.meloza.app`);
