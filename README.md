# MarginKit — SaaS Payment Gateway Fee & LLM API Profit Margin Calculators

[![Open Calculators](https://img.shields.io/badge/60%2B_Live_Calculators-marginkit.meloza.app-2563eb?style=for-the-badge)](https://marginkit.meloza.app)
[![Payment Fees](https://img.shields.io/badge/Compare-Creem_vs_Stripe_vs_LemonSqueezy_vs_Paddle-10b981?style=for-the-badge)](https://marginkit.meloza.app)

> **Protect your AI SaaS & indie digital product margins.** MarginKit hosts **60+ interactive, zero-signup calculators** comparing Merchant-of-Record & payment gateway fees (**Creem, Stripe, Lemon Squeezy, Paddle, Gumroad, App Store Small Business**) alongside real-time **LLM API token cost & self-hosted GPU break-even models** (**Claude 4, GPT-4.1, o3, Gemini 2.5, DeepSeek V3**).

👉 **Run Free Interactive Margin Calculators:** **[https://marginkit.meloza.app](https://marginkit.meloza.app)**

---

## Popular Interactive Calculators
- **Payment Fee Comparisons:** [Creem vs Stripe](https://marginkit.meloza.app/creem-vs-stripe-fee-calculator.html) · [Creem vs Lemon Squeezy](https://marginkit.meloza.app/creem-vs-lemonsqueezy-fee-calculator.html) · [Stripe Billing Alternative](https://marginkit.meloza.app/stripe-billing-alternative-for-ai-saas.html) · [Lemon Squeezy Alternative](https://marginkit.meloza.app/lemonsqueezy-alternative-calculator.html)
- **AI SaaS Unit Economics:** [AI Wrapper Profit Margin Calculator](https://marginkit.meloza.app/ai-wrapper-profit-margin-calculator.html) · [Prevent Runaway OpenAI/Anthropic Bills](https://marginkit.meloza.app/prevent-runaway-openai-anthropic-api-bills-calculator.html) · [RAG Prompt Caching Savings Calculator](https://marginkit.meloza.app/rag-prompt-caching-savings-calculator.html)
- **LLM Head-to-Head Cost Matrix:** [Claude Sonnet 4 vs Gemini 2.5 Pro](https://marginkit.meloza.app/claude-sonnet-4-vs-gemini-2-5-pro-api-cost-calculator.html) · [Claude Sonnet 4 vs DeepSeek V3](https://marginkit.meloza.app/claude-sonnet-4-vs-deepseek-v3-api-cost-calculator.html)

---

## Free CLI Margin Estimator: `llm_margin_calc.mjs`

Quickly check net gross margin after payment fees + monthly per-user LLM token spend from your terminal:

```bash
node examples/llm_margin_calc.mjs --price 29 --input-m 2.5 --output-m 0.8
```

## Production TypeScript Kits
- **[SaaS Billing & AI Token Quota Guard Kit ($29)](https://marginkit.meloza.app/pricing.html)** — Unified Stripe + Creem webhooks & per-user USD token circuit breaker.
- **[Multi-LLM Smart Router & Prompt-Cache Cost Cutter Kit ($39)](https://marginkit.meloza.app/pricing.html)** — Cut LLM API bills 55–75% with complexity routing, Anthropic cache headers & 429 failover.
