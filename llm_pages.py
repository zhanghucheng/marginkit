"""
Programmatic SEO Generator Module for 36 LLM API Cost, Prompt Caching & Self-Hosted GPU Break-Even Pages.
"""

import json
import itertools
from pathlib import Path

LLM_MODELS = {
    "claude-sonnet-4": {
        "name": "Claude Sonnet 4",
        "vendor": "Anthropic",
        "in_1m": 3.00,
        "cached_1m": 0.30,
        "out_1m": 15.00,
        "ctx": "200K",
        "strength": "Top-tier coding, agentic tool use & nuanced writing",
    },
    "claude-opus-4": {
        "name": "Claude Opus 4",
        "vendor": "Anthropic",
        "in_1m": 15.00,
        "cached_1m": 1.50,
        "out_1m": 75.00,
        "ctx": "200K",
        "strength": "Deepest complex architecture & autonomous research",
    },
    "gpt-4-1": {
        "name": "GPT-4.1",
        "vendor": "OpenAI",
        "in_1m": 2.00,
        "cached_1m": 0.50,
        "out_1m": 8.00,
        "ctx": "1M",
        "strength": "1M context window, reliable structured JSON & instruction following",
    },
    "gpt-4-1-mini": {
        "name": "GPT-4.1 mini",
        "vendor": "OpenAI",
        "in_1m": 0.40,
        "cached_1m": 0.10,
        "out_1m": 1.60,
        "ctx": "1M",
        "strength": "High-throughput UI copilot & fast RAG synthesis",
    },
    "openai-o3": {
        "name": "OpenAI o3",
        "vendor": "OpenAI",
        "in_1m": 2.00,
        "cached_1m": 0.50,
        "out_1m": 8.00,
        "ctx": "200K",
        "strength": "Chain-of-thought math, science, and algorithmic debugging",
    },
    "gemini-2-5-pro": {
        "name": "Gemini 2.5 Pro",
        "vendor": "Google",
        "in_1m": 1.25,
        "cached_1m": 0.31,
        "out_1m": 10.00,
        "ctx": "1M+",
        "strength": "Massive multimodal repo/video context at aggressive input pricing",
    },
    "gemini-2-5-flash": {
        "name": "Gemini 2.5 Flash",
        "vendor": "Google",
        "in_1m": 0.15,
        "cached_1m": 0.04,
        "out_1m": 0.60,
        "ctx": "1M",
        "strength": "Ultra-low latency classification, extraction & high-volume agents",
    },
    "deepseek-v3": {
        "name": "DeepSeek V3",
        "vendor": "DeepSeek",
        "in_1m": 0.27,
        "cached_1m": 0.07,
        "out_1m": 1.10,
        "ctx": "128K",
        "strength": "Near-frontier coding & reasoning at ~1/10th legacy frontier cost",
    },
}

LLM_WORKLOAD_PAGES = [
    {
        "slug": "llm-api-token-cost-calculator",
        "title": "LLM API Token Cost & Router Savings Calculator (2026) — Claude, GPT-4.1, Gemini, DeepSeek",
        "h1": "LLM API Token Cost & Multi-Model Router Calculator",
        "desc": "Calculate exact monthly API bills across Claude Sonnet 4, Opus 4, GPT-4.1, o3, Gemini 2.5 Pro/Flash & DeepSeek V3 — including prompt caching and smart-router savings.",
        "reqs": 150000,
        "in_tok": 2800,
        "out_tok": 650,
        "cache_pct": 45,
        "router_pct": 60,
        "hl": ["claude-sonnet-4", "gpt-4-1", "gemini-2-5-flash"],
    },
    {
        "slug": "self-hosted-h100-vs-llm-api-breakeven-calculator",
        "title": "Self-Hosted H100 / A100 GPU vs LLM API Break-Even Calculator (2026)",
        "h1": "Dedicated Cloud GPU (H100 / L40S) vs Serverless LLM API Break-Even Calculator",
        "desc": "Find the exact daily request & token threshold where renting a dedicated $1.99/hr H100 GPU beats paying per-token OpenAI or Anthropic API rates.",
        "reqs": 600000,
        "in_tok": 2000,
        "out_tok": 500,
        "cache_pct": 30,
        "router_pct": 50,
        "hl": ["claude-sonnet-4", "deepseek-v3"],
    },
    {
        "slug": "rag-prompt-caching-savings-calculator",
        "title": "Anthropic & OpenAI Prompt Caching Savings Calculator for RAG Apps",
        "h1": "RAG & Long-Context Prompt Caching ROI Calculator",
        "desc": "Model how 50%–90% ephemeral prompt cache hits slash large system-prompt and document-context LLM bills across Claude, GPT-4.1, and Gemini.",
        "reqs": 200000,
        "in_tok": 8500,
        "out_tok": 450,
        "cache_pct": 75,
        "router_pct": 40,
        "hl": ["claude-sonnet-4", "gemini-2-5-pro"],
    },
    {
        "slug": "ai-coding-agent-token-cost-calculator",
        "title": "AI Coding Agent & SWE Autonomous Loop Token Cost Calculator",
        "h1": "Autonomous Coding Agent Monthly Token Spend Calculator",
        "desc": "Estimate unit economics for multi-step coding agents running 15K+ input tokens per turn across Claude Sonnet 4, Opus 4, GPT-4.1, and DeepSeek V3.",
        "reqs": 80000,
        "in_tok": 14000,
        "out_tok": 1200,
        "cache_pct": 65,
        "router_pct": 45,
        "hl": ["claude-sonnet-4", "claude-opus-4", "gpt-4-1"],
    },
    {
        "slug": "customer-support-ai-bot-cost-calculator",
        "title": "AI Customer Support Chatbot Cost per Ticket Calculator",
        "h1": "AI Support Agent Cost per Resolved Ticket Calculator",
        "desc": "Compute exact LLM inference cost per support conversation and see how routing 70% of FAQ tickets to Gemini Flash or GPT-4.1 mini protects SaaS margins.",
        "reqs": 300000,
        "in_tok": 1800,
        "out_tok": 350,
        "cache_pct": 55,
        "router_pct": 75,
        "hl": ["gpt-4-1-mini", "gemini-2-5-flash"],
    },
    {
        "slug": "multi-llm-router-cost-savings-calculator",
        "title": "Multi-LLM Smart Router Cost Reduction Calculator (Fast + Frontier Hybrid)",
        "h1": "Hybrid Fast + Frontier LLM Routing Savings Simulator",
        "desc": "Simulate splitting traffic between a fast model (Gemini 2.5 Flash / DeepSeek V3) and a frontier model (Claude Sonnet 4 / GPT-4.1) to cut inference bills by up to 72%.",
        "reqs": 250000,
        "in_tok": 3200,
        "out_tok": 700,
        "cache_pct": 50,
        "router_pct": 70,
        "hl": ["claude-sonnet-4", "gemini-2-5-flash", "deepseek-v3"],
    },
    {
        "slug": "batch-api-50-percent-discount-calculator",
        "title": "OpenAI & Anthropic Async Batch API Cost Calculator (50% Off)",
        "h1": "Async Batch Processing LLM Cost & Throughput Calculator",
        "desc": "Compare real-time vs async workloads and see how combining prompt caching + tiered model routing outperforms raw single-model batching.",
        "reqs": 500000,
        "in_tok": 2400,
        "out_tok": 600,
        "cache_pct": 60,
        "router_pct": 65,
        "hl": ["gpt-4-1", "gpt-4-1-mini", "deepseek-v3"],
    },
    {
        "slug": "vram-gpu-sizing-7b-70b-405b-calculator",
        "title": "LLM Self-Hosting GPU Cluster Cost vs Cloud API Calculator (8B / 70B / 671B)",
        "h1": "Open-Weight LLM GPU Hosting vs Managed API Cost Calculator",
        "desc": "Compare 24x7 dedicated GPU rental ($180/mo RTX 4090, $1,450/mo H100, $11,600/mo 8xH100) against pay-per-token APIs.",
        "reqs": 450000,
        "in_tok": 2500,
        "out_tok": 550,
        "cache_pct": 40,
        "router_pct": 55,
        "hl": ["deepseek-v3", "gemini-2-5-flash", "gpt-4-1"],
    },
]


def router_cta_html(config: dict) -> str:
    r = config["router_product"]
    b = config["bundle_product"]
    return f"""
    <div class="cta-box" id="router-kit">
      <div>
        <span class="badge">Drop-In TypeScript SDK — Cut LLM Bills 55%–75%</span>
        <h2>{r['name']}</h2>
        <p>{r['tagline']}</p>
        <p style="margin-top:8px;font-size:0.86rem;color:var(--accent);">
          ★ Or grab the <strong>2-in-1 Complete Suite</strong> (Creem+Stripe Billing Guard + Multi-LLM Router) for <strong>${b['price_usd']}</strong> (save $19).
        </p>
      </div>
      <div style="text-align:right;display:flex;flex-direction:column;gap:8px;align-items:flex-end;">
        <a class="btn-primary" href="{b['checkout_url_usd']}" rel="noopener">Get 2-in-1 Complete Suite — ${b['price_usd']} →</a>
        <a href="{r['checkout_url_usd']}" rel="noopener" style="font-size:0.86rem;color:var(--brand);">Or Router Kit Only — ${r['price_usd']} →</a>
      </div>
    </div>
    """


def render_llm_page(
    slug: str,
    title: str,
    h1: str,
    desc: str,
    reqs: int,
    in_tok: int,
    out_tok: int,
    cache_pct: int,
    router_pct: int,
    hl_keys: list[str],
    faqs: list[tuple[str, str]],
    all_llm_links: list[tuple[str, str]],
    config: dict,
    shared_css: str,
    nav_fn,
    footer_fn,
) -> str:
    faq_ld = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": q,
                "acceptedAnswer": {"@type": "Answer", "text": a},
            }
            for q, a in faqs
        ],
    }
    faq_blocks = "\n".join(
        f'<div class="faq-item"><h3>{q}</h3><p>{a}</p></div>' for q, a in faqs
    )
    cards = "\n".join(
        f'<a class="link-card" href="./{s}.html">{t}</a>'
        for s, t in all_llm_links
        if s != slug
    )
    canonical = f"{config['site_url']}/{slug}.html"

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title}</title>
  <meta name="description" content="{desc}" />
  <link rel="canonical" href="{canonical}" />
  <style>{shared_css}</style>
  <script type="application/ld+json">{json.dumps(faq_ld)}</script>
</head>
<body>
  <div class="container">
    {nav_fn()}
    <section class="hero">
      <span class="badge">2026 Frontier & Fast LLM API Pricing + GPU Break-Even</span>
      <h1>{h1}</h1>
      <p class="subtitle">{desc}</p>
    </section>

    <div class="grid-calc">
      <div class="panel">
        <div class="field">
          <label>Monthly API Requests <strong id="lbl-reqs">{reqs:,}</strong></label>
          <input type="range" id="inp-reqs" min="5000" max="2000000" step="5000" value="{reqs}" />
        </div>
        <div class="field">
          <label>Avg Input Tokens / Req <strong id="lbl-in">{in_tok:,}</strong></label>
          <input type="range" id="inp-in" min="200" max="32000" step="200" value="{in_tok}" />
        </div>
        <div class="field">
          <label>Avg Output Tokens / Req <strong id="lbl-out">{out_tok:,}</strong></label>
          <input type="range" id="inp-out" min="50" max="4000" step="50" value="{out_tok}" />
        </div>
        <div class="field">
          <label>Prompt Cache Hit Share <strong id="lbl-cache">{cache_pct}%</strong></label>
          <input type="range" id="inp-cache" min="0" max="95" step="5" value="{cache_pct}" />
        </div>
        <div class="field" style="margin-bottom:0;">
          <label>Smart Router Fast-Tier Share <strong id="lbl-router">{router_pct}%</strong></label>
          <input type="range" id="inp-router" min="0" max="90" step="5" value="{router_pct}" />
        </div>
      </div>

      <div class="panel">
        <div class="kpi-row">
          <div class="kpi">
            <div class="k-label">Monthly Token Volume</div>
            <div class="k-val" id="kpi-tok">0M</div>
            <div class="k-sub" id="kpi-tok-sub">input + output</div>
          </div>
          <div class="kpi">
            <div class="k-label">Smart Router Hybrid Bill</div>
            <div class="k-val" style="color:var(--accent);" id="kpi-hybrid">$0</div>
            <div class="k-sub" id="kpi-saved-router">vs pure Sonnet 4</div>
          </div>
          <div class="kpi">
            <div class="k-label">1x H100 GPU Break-Even</div>
            <div class="k-val" style="color:var(--brand);" id="kpi-gpu">API Wins</div>
            <div class="k-sub">vs $1,450/mo dedicated H100</div>
          </div>
        </div>

        <div style="overflow-x:auto;">
          <table>
            <thead>
              <tr>
                <th>Model</th>
                <th>Context</th>
                <th class="num">No-Cache / Mo</th>
                <th class="num">With Cache / Mo</th>
                <th class="num">Cost / 1K Reqs</th>
              </tr>
            </thead>
            <tbody id="llm-tbody"></tbody>
          </table>
        </div>
      </div>
    </div>

    {router_cta_html(config)}

    <section class="section">
      <h2>Frequently Asked Questions</h2>
      {faq_blocks}
    </section>

    <section class="section">
      <h2>More LLM API Cost & Break-Even Calculators</h2>
      <div class="links-grid">
        {cards}
      </div>
    </section>

    {footer_fn()}
  </div>

  <script>
    const MODELS = {json.dumps(LLM_MODELS)};
    const HL = new Set({json.dumps(hl_keys)});
    const elReqs = document.getElementById('inp-reqs');
    const elIn = document.getElementById('inp-in');
    const elOut = document.getElementById('inp-out');
    const elCache = document.getElementById('inp-cache');
    const elRouter = document.getElementById('inp-router');

    function money(v) {{
      return v < 10 ? '$' + v.toFixed(2) : '$' + Math.round(v).toLocaleString('en-US');
    }}

    function calcModel(m, totalInM, totalOutM, cacheRatio) {{
      const raw = totalInM * m.in_1m + totalOutM * m.out_1m;
      const cached = totalInM * (1 - cacheRatio) * m.in_1m + totalInM * cacheRatio * m.cached_1m + totalOutM * m.out_1m;
      return {{ raw, cached }};
    }}

    function render() {{
      const reqs = parseInt(elReqs.value, 10);
      const inTok = parseInt(elIn.value, 10);
      const outTok = parseInt(elOut.value, 10);
      const cacheRatio = parseInt(elCache.value, 10) / 100;
      const routerRatio = parseInt(elRouter.value, 10) / 100;

      document.getElementById('lbl-reqs').textContent = reqs.toLocaleString('en-US');
      document.getElementById('lbl-in').textContent = inTok.toLocaleString('en-US');
      document.getElementById('lbl-out').textContent = outTok.toLocaleString('en-US');
      document.getElementById('lbl-cache').textContent = Math.round(cacheRatio * 100) + '%';
      document.getElementById('lbl-router').textContent = Math.round(routerRatio * 100) + '%';

      const totalInM = (reqs * inTok) / 1_000_000;
      const totalOutM = (reqs * outTok) / 1_000_000;
      const totalM = totalInM + totalOutM;

      document.getElementById('kpi-tok').textContent = totalM >= 1000 ? (totalM / 1000).toFixed(2) + 'B' : Math.round(totalM).toLocaleString('en-US') + 'M';
      document.getElementById('kpi-tok-sub').textContent = Math.round(totalInM) + 'M in / ' + Math.round(totalOutM) + 'M out';

      const sonnet = calcModel(MODELS['claude-sonnet-4'], totalInM, totalOutM, cacheRatio);
      const flash = calcModel(MODELS['gemini-2-5-flash'], totalInM, totalOutM, cacheRatio);
      const hybrid = sonnet.cached * (1 - routerRatio) + flash.cached * routerRatio;
      const savedPct = sonnet.raw > 0 ? Math.round(((sonnet.raw - hybrid) / sonnet.raw) * 100) : 0;

      document.getElementById('kpi-hybrid').textContent = money(hybrid);
      document.getElementById('kpi-saved-router').textContent = 'Saves ' + savedPct + '% vs uncached Sonnet 4';

      const h100Monthly = 1450;
      const gpuEl = document.getElementById('kpi-gpu');
      if (hybrid > h100Monthly) {{
        gpuEl.textContent = 'Rent GPU (-' + money(hybrid - h100Monthly) + ')';
        gpuEl.style.color = 'var(--warn)';
      }} else {{
        gpuEl.textContent = 'Stay on API';
        gpuEl.style.color = 'var(--brand)';
      }}

      const rows = Object.entries(MODELS).map(([k, m]) => {{
        const c = calcModel(m, totalInM, totalOutM, cacheRatio);
        return {{ key: k, ...m, ...c, per1k: (c.cached / reqs) * 1000 }};
      }}).sort((a, b) => a.cached - b.cached);

      document.getElementById('llm-tbody').innerHTML = rows.map((r, i) => {{
        const isHl = HL.has(r.key);
        return `<tr class="${{isHl ? 'best-row' : ''}}">
          <td style="${{isHl ? 'font-weight:700;' : ''}}">${{r.name}} <span style="color:var(--muted);font-size:0.78rem;">(${{r.vendor}})</span>${{i === 0 ? '<span class="pill-best">LOWEST</span>' : ''}}</td>
          <td>${{r.ctx}}</td>
          <td class="num" style="color:var(--muted);">${{money(r.raw)}}</td>
          <td class="num" style="font-weight:700;">${{money(r.cached)}}</td>
          <td class="num">$${{r.per1k.toFixed(2)}}</td>
        </tr>`;
      }}).join('');
    }}

    [elReqs, elIn, elOut, elCache, elRouter].forEach(el => el.addEventListener('input', render));
    render();
  </script>
</body>
</html>
"""


def build_all_llm_pages(
    dist_dir: Path,
    config: dict,
    shared_css: str,
    nav_fn,
    footer_fn,
) -> list[tuple[str, str]]:
    llm_links: list[tuple[str, str]] = []
    pairs = list(itertools.combinations(LLM_MODELS.keys(), 2))

    for sc in LLM_WORKLOAD_PAGES:
        llm_links.append((sc["slug"], sc["h1"]))
    for a_key, b_key in pairs:
        ma, mb = LLM_MODELS[a_key], LLM_MODELS[b_key]
        slug = f"{a_key}-vs-{b_key}-api-cost-calculator"
        llm_links.append((slug, f"{ma['name']} vs {mb['name']} API Cost"))

    # Render 8 workload pages
    for sc in LLM_WORKLOAD_PAGES:
        html = render_llm_page(
            slug=sc["slug"],
            title=sc["title"],
            h1=sc["h1"],
            desc=sc["desc"],
            reqs=sc["reqs"],
            in_tok=sc["in_tok"],
            out_tok=sc["out_tok"],
            cache_pct=sc["cache_pct"],
            router_pct=sc["router_pct"],
            hl_keys=sc["hl"],
            faqs=[
                (
                    "How much does prompt caching really save in production AI apps?",
                    "Anthropic ephemeral caching reduces cached input token rates by 90% ($3.00 -> $0.30/1M on Claude Sonnet 4), while OpenAI and Gemini cut cached prefix input costs by 75%. Placing static system prompts and RAG context first routinely lowers total bills by 40%–65%.",
                ),
                (
                    "When does renting a dedicated H100 GPU beat serverless LLM APIs?",
                    "A single dedicated cloud H100 (~$1.99/hr or ~$1,450/mo) becomes cheaper than frontier APIs once sustained hybrid API spend exceeds ~$1,500–$2,000/month with predictable 24/7 utilization.",
                ),
            ],
            all_llm_links=llm_links,
            config=config,
            shared_css=shared_css,
            nav_fn=nav_fn,
            footer_fn=footer_fn,
        )
        (dist_dir / f"{sc['slug']}.html").write_text(html, encoding="utf-8")

    # Render 28 pairwise model comparison pages
    for a_key, b_key in pairs:
        ma, mb = LLM_MODELS[a_key], LLM_MODELS[b_key]
        slug = f"{a_key}-vs-{b_key}-api-cost-calculator"
        html = render_llm_page(
            slug=slug,
            title=f"{ma['name']} vs {mb['name']} API Pricing & Token Cost Calculator (2026)",
            h1=f"{ma['name']} vs {mb['name']}: Exact API Token Cost Calculator",
            desc=f"Compare {ma['name']} (${ma['in_1m']}/${ma['out_1m']} per 1M) vs {mb['name']} (${mb['in_1m']}/${mb['out_1m']} per 1M) monthly spend with prompt caching and smart-router hybrid offloading.",
            reqs=200000,
            in_tok=3000,
            out_tok=650,
            cache_pct=50,
            router_pct=60,
            hl_keys=[a_key, b_key],
            faqs=[
                (
                    f"Is {ma['name']} cheaper than {mb['name']} per 1M tokens?",
                    f"{ma['name']} ({ma['vendor']}) charges ${ma['in_1m']:.2f}/1M input (${ma['cached_1m']:.2f} cached) and ${ma['out_1m']:.2f}/1M output ({ma['strength']}). {mb['name']} ({mb['vendor']}) charges ${mb['in_1m']:.2f}/1M input (${mb['cached_1m']:.2f} cached) and ${mb['out_1m']:.2f}/1M output ({mb['strength']}).",
                ),
                (
                    f"Can I combine {ma['name']} and {mb['name']} in the same SaaS backend?",
                    "Yes — using a complexity router with automatic HTTP 429/5xx failover lets you serve routine requests on the cheaper model while reserving the higher-cost model for complex code or reasoning turns.",
                ),
            ],
            all_llm_links=llm_links,
            config=config,
            shared_css=shared_css,
            nav_fn=nav_fn,
            footer_fn=footer_fn,
        )
        (dist_dir / f"{slug}.html").write_text(html, encoding="utf-8")

    return llm_links
