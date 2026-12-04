#!/usr/bin/env python3
"""
MarginKit Programmatic SEO Static Site Generator (Zero-Dependency)
Generates 20+ high-intent SaaS fee comparison & AI margin calculator pages,
plus Creem.io merchant compliance pages (Pricing, Terms, Privacy, Refund),
sitemap.xml, and robots.txt.
"""

import json
import shutil
import itertools
from pathlib import Path
from datetime import date
from llm_pages import build_all_llm_pages

ROOT = Path(__file__).parent
CONFIG = json.loads((ROOT / "config.json").read_text(encoding="utf-8"))
DIST = ROOT / "docs"

PROVIDERS = {
    "creem": {
        "name": "Creem",
        "pct": 0.039,
        "fixed": 0.40,
        "intl_extra": 0.0,
        "tax_handled": True,
        "payout_note": "Supports global payouts + direct Alipay for indie founders",
        "pros": "3.9% + $0.40 flat MoR fee, global sales tax/VAT handled, fast indie onboarding",
        "cons": "Newer ecosystem than Stripe; $50 minimum payout threshold",
    },
    "stripe": {
        "name": "Stripe",
        "pct": 0.029,
        "fixed": 0.30,
        "intl_extra": 0.015,
        "tax_handled": False,
        "payout_note": "Requires supported country entity (e.g. US LLC / HK / EU) + +0.5% for Stripe Tax & +0.7% Billing",
        "pros": "Lowest domestic US card base fee (2.9% + $0.30), deepest API ecosystem",
        "cons": "+1.5% international cards, +1% FX, +0.5% Stripe Tax; no mainland China individual onboarding",
    },
    "lemonsqueezy": {
        "name": "Lemon Squeezy",
        "pct": 0.050,
        "fixed": 0.50,
        "intl_extra": 0.015,
        "tax_handled": True,
        "payout_note": "Merchant of Record (acquired by Stripe); +1.5% international card surcharge",
        "pros": "Full MoR global VAT compliance, clean digital product checkout",
        "cons": "5% + $0.50 base plus extra fees on international payments & PayPal payouts",
    },
    "paddle": {
        "name": "Paddle",
        "pct": 0.050,
        "fixed": 0.50,
        "intl_extra": 0.0,
        "tax_handled": True,
        "payout_note": "Enterprise-grade Merchant of Record for B2B/B2C SaaS",
        "pros": "All-in 5% + $0.50 with no international card surcharges, strong B2B invoicing",
        "cons": "Strict manual domain & SaaS product review; no generic digital downloads",
    },
    "gumroad": {
        "name": "Gumroad",
        "pct": 0.100,
        "fixed": 0.50,
        "intl_extra": 0.029,
        "tax_handled": True,
        "payout_note": "10% + $0.50 + processor fee (~2.9%+$0.30); 30% on Marketplace discovery",
        "pros": "Instant setup for ebooks, templates, and creator packs",
        "cons": "Effective fee ~13%+ per direct sale, eating massive SaaS/creator margin",
    },
    "appstore_sbp": {
        "name": "Apple App Store (15% SBP)",
        "pct": 0.150,
        "fixed": 0.00,
        "intl_extra": 0.0,
        "tax_handled": True,
        "payout_note": "15% under $1M/yr Small Business Program ($99/yr Apple Developer fee)",
        "pros": "Native iOS in-app purchase trust & frictionless Apple Pay conversion",
        "cons": "15% gross cut (30% above $1M) + $99/yr fixed fee + strict App Review rules",
    },
}

NICHE_SCENARIOS = [
    {
        "slug": "ai-wrapper-profit-margin-calculator",
        "title": "AI Wrapper & Agent SaaS Profit Margin Calculator (2026)",
        "h1": "AI SaaS & LLM Wrapper Net Margin Calculator",
        "desc": "Calculate exact take-home profit for your AI SaaS after LLM token costs (Claude, GPT, Gemini, DeepSeek) and MoR payment gateway fees.",
        "price": 29,
        "users": 250,
        "ai_cost": 3.20,
        "intl_share": 60,
        "focus_a": "creem",
        "focus_b": "lemonsqueezy",
    },
    {
        "slug": "micro-saas-pricing-fee-calculator",
        "title": "Micro-SaaS Subscription Fee & Break-Even Calculator",
        "h1": "Micro-SaaS Subscription Fee & Net Revenue Calculator",
        "desc": "Compare Stripe, Paddle, Creem, Lemon Squeezy, and Gumroad fees on $9-$99/mo Micro-SaaS plans.",
        "price": 19,
        "users": 400,
        "ai_cost": 0.50,
        "intl_share": 55,
        "focus_a": "stripe",
        "focus_b": "paddle",
    },
    {
        "slug": "digital-product-boilerplate-fee-calculator",
        "title": "Digital Product & Code Boilerplate Fee Calculator ($29-$199)",
        "h1": "Indie Boilerplate & Template Checkout Fee Calculator",
        "desc": "See how much Gumroad vs Creem vs Lemon Squeezy really takes on $29-$199 digital downloads and code kits.",
        "price": 49,
        "users": 150,
        "ai_cost": 0.00,
        "intl_share": 70,
        "focus_a": "gumroad",
        "focus_b": "creem",
    },
    {
        "slug": "low-ticket-9-dollar-saas-fee-trap-calculator",
        "title": "$9/mo SaaS Fixed-Fee Trap Calculator: Why $0.50 Fees Hurt",
        "h1": "$5–$9 Low-Ticket Subscription Fee Erosion Calculator",
        "desc": "Discover how fixed per-transaction fees ($0.30-$0.50) eat up to 12% of low-ticket SaaS subscriptions and how to price smarter.",
        "price": 9,
        "users": 600,
        "ai_cost": 0.80,
        "intl_share": 50,
        "focus_a": "creem",
        "focus_b": "lemonsqueezy",
    },
    {
        "slug": "stripe-billing-alternative-for-ai-saas",
        "title": "Stripe Billing Alternative for AI SaaS: MoR Tax & Token Margin Calculator (2026)",
        "h1": "Best Stripe Billing Alternative for AI SaaS: Fee & Tax Margin Calculator",
        "desc": "Compare Stripe (+0.7% Billing, +0.5% Tax, +1.5% international cards) vs Merchant of Record alternatives like Creem, Paddle, and Lemon Squeezy.",
        "price": 29,
        "users": 350,
        "ai_cost": 3.50,
        "intl_share": 65,
        "focus_a": "creem",
        "focus_b": "stripe",
    },
    {
        "slug": "lemonsqueezy-alternative-calculator",
        "title": "Lemon Squeezy Alternative Fee Calculator (2026): Save on Global Checkout",
        "h1": "Lemon Squeezy Alternative Net Take-Home & MoR Fee Calculator",
        "desc": "Looking for a lower-fee Lemon Squeezy alternative after the Stripe acquisition? Calculate exact net payouts across Creem (3.9%+$0.40), Paddle, and Stripe.",
        "price": 39,
        "users": 300,
        "ai_cost": 1.20,
        "intl_share": 70,
        "focus_a": "creem",
        "focus_b": "lemonsqueezy",
    },
    {
        "slug": "prevent-runaway-openai-anthropic-api-bills-calculator",
        "title": "Prevent Runaway OpenAI & Anthropic API Bills: Per-User Token Cap Calculator",
        "h1": "AI SaaS Runaway Token Bill & Per-User USD Circuit-Breaker Calculator",
        "desc": "Model how heavy power users wipe out subscription profit margins—and calculate your guaranteed net margin with a per-user USD token quota guard.",
        "price": 29,
        "users": 200,
        "ai_cost": 6.50,
        "intl_share": 55,
        "focus_a": "creem",
        "focus_b": "paddle",
    },
]

SHARED_CSS = """
:root {
  --bg: #0b0f17;
  --card: #131a27;
  --card-alt: #182234;
  --border: #25324a;
  --text: #eef2f9;
  --muted: #95a3b9;
  --brand: #38bdf8;
  --accent: #34d399;
  --warn: #fbbf24;
  --danger: #f87171;
}
* { box-sizing: border-box; margin: 0; padding: 0; }
body {
  font-family: -apple-system, BlinkMacSystemFont, "Inter", "Segoe UI", Roboto, sans-serif;
  background: var(--bg);
  color: var(--text);
  line-height: 1.6;
}
a { color: var(--brand); text-decoration: none; }
a:hover { text-decoration: underline; }
.container { max-width: 1060px; margin: 0 auto; padding: 24px 20px 64px; }
header {
  display: flex; justify-content: space-between; align-items: center;
  padding-bottom: 20px; margin-bottom: 28px; border-bottom: 1px solid var(--border);
  flex-wrap: wrap; gap: 12px;
}
.logo { font-weight: 800; font-size: 1.25rem; color: var(--text); letter-spacing: -0.02em; }
.logo span { color: var(--brand); }
nav { display: flex; gap: 18px; font-size: 0.92rem; }
nav a { color: var(--muted); }
nav a:hover { color: var(--text); text-decoration: none; }
.hero { margin-bottom: 28px; }
.badge {
  display: inline-block; font-size: 0.78rem; font-weight: 600;
  color: var(--accent); background: rgba(52, 211, 153, 0.12);
  border: 1px solid rgba(52, 211, 153, 0.3); padding: 4px 10px; border-radius: 999px;
  margin-bottom: 10px;
}
h1 { font-size: clamp(1.65rem, 3.2vw, 2.35rem); line-height: 1.22; letter-spacing: -0.02em; margin-bottom: 10px; }
.subtitle { color: var(--muted); font-size: 1.03rem; max-width: 780px; }
.grid-calc {
  display: grid; grid-template-columns: 340px 1fr; gap: 20px; margin: 24px 0 32px;
}
@media (max-width: 820px) { .grid-calc { grid-template-columns: 1fr; } }
.panel {
  background: var(--card); border: 1px solid var(--border);
  border-radius: 14px; padding: 20px;
}
.field { margin-bottom: 16px; }
.field label {
  display: flex; justify-content: space-between; font-size: 0.88rem;
  color: var(--muted); margin-bottom: 6px; font-weight: 500;
}
.field label strong { color: var(--text); font-variant-numeric: tabular-nums; }
input[type="range"] { width: 100%; accent-color: var(--brand); cursor: pointer; }
select, input[type="number"] {
  width: 100%; padding: 9px 11px; border-radius: 8px;
  border: 1px solid var(--border); background: var(--bg); color: var(--text); font-size: 0.95rem;
}
.kpi-row {
  display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px; margin-bottom: 16px;
}
@media (max-width: 600px) { .kpi-row { grid-template-columns: 1fr; } }
.kpi {
  background: var(--card-alt); border: 1px solid var(--border);
  border-radius: 10px; padding: 14px;
}
.kpi .k-label { font-size: 0.78rem; color: var(--muted); text-transform: uppercase; letter-spacing: 0.04em; }
.kpi .k-val { font-size: 1.45rem; font-weight: 700; margin-top: 4px; font-variant-numeric: tabular-nums; }
.kpi .k-sub { font-size: 0.78rem; color: var(--muted); margin-top: 2px; }
table { width: 100%; border-collapse: collapse; font-size: 0.92rem; }
th, td { text-align: left; padding: 11px 10px; border-bottom: 1px solid var(--border); }
th { color: var(--muted); font-weight: 600; font-size: 0.8rem; text-transform: uppercase; }
td.num, th.num { text-align: right; font-variant-numeric: tabular-nums; }
tr.best-row { background: rgba(52, 211, 153, 0.08); }
.pill-best {
  font-size: 0.72rem; background: var(--accent); color: #06281e;
  padding: 2px 7px; border-radius: 99px; font-weight: 700; margin-left: 6px;
}
.cta-box {
  background: linear-gradient(135deg, #13233a 0%, #102a2a 100%);
  border: 1px solid rgba(56, 189, 248, 0.4);
  border-radius: 14px; padding: 24px; margin: 32px 0;
  display: flex; justify-content: space-between; align-items: center; gap: 20px; flex-wrap: wrap;
}
.cta-box h2 { font-size: 1.25rem; margin-bottom: 6px; }
.cta-box p { color: var(--muted); font-size: 0.94rem; max-width: 620px; }
.btn-primary {
  display: inline-block; background: var(--accent); color: #052219;
  font-weight: 700; padding: 12px 20px; border-radius: 10px; font-size: 0.95rem;
  white-space: nowrap;
}
.btn-primary:hover { opacity: 0.92; text-decoration: none; }
.section { margin-top: 36px; }
.section h2 { font-size: 1.3rem; margin-bottom: 14px; }
.faq-item {
  background: var(--card); border: 1px solid var(--border);
  border-radius: 10px; padding: 16px 18px; margin-bottom: 12px;
}
.faq-item h3 { font-size: 1rem; margin-bottom: 6px; color: var(--text); }
.faq-item p { color: var(--muted); font-size: 0.92rem; }
.links-grid {
  display: grid; grid-template-columns: repeat(auto-fill, minmax(260px, 1fr)); gap: 10px;
}
.link-card {
  display: block; background: var(--card); border: 1px solid var(--border);
  padding: 12px 14px; border-radius: 10px; color: var(--text); font-size: 0.88rem;
}
.link-card:hover { border-color: var(--brand); text-decoration: none; }
footer {
  margin-top: 56px; padding-top: 22px; border-top: 1px solid var(--border);
  display: flex; justify-content: space-between; flex-wrap: wrap; gap: 12px;
  color: var(--muted); font-size: 0.85rem;
}
.prose h2 { margin: 24px 0 10px; font-size: 1.25rem; }
.prose p, .prose li { color: var(--muted); margin-bottom: 10px; }
.prose ul { padding-left: 20px; }
"""


def nav_html() -> str:
    return f"""
    <header>
      <a class="logo" href="./index.html">Margin<span>Kit</span></a>
      <nav>
        <a href="./index.html">Gateway Fees</a>
        <a href="./llm-api-token-cost-calculator.html">LLM API Costs</a>
        <a href="./ai-wrapper-profit-margin-calculator.html">AI Margin</a>
        <a href="./pricing.html">Code Kits ($29–$49)</a>
        <a href="./terms.html">Terms</a>
        <a href="./refund.html">Refund</a>
      </nav>
    </header>
    """


def analytics_tag() -> str:
    return (
        '<script data-meloza-analytics="marginkit">'
        "(function(){try{if(location.protocol!=='https:'||navigator.webdriver||"
        "/bot|crawl|spider|slurp|headless|lighthouse|pagespeed|gtmetrix|pingdom|curl|wget|python/i.test(navigator.userAgent||''))return;"
        "var s='marginkit',d=new Date(Date.now()+288e5).toISOString().slice(0,10).replace(/-/g,'_'),"
        "b='https://abacus.jasoncameron.dev/hit/meloza_analytics_9f4c2e8a/';"
        "fetch(b+'pv_'+s+'_'+d,{mode:'cors',keepalive:true}).catch(function(){});"
        "fetch(b+'tot_'+s,{mode:'cors',keepalive:true}).catch(function(){});"
        "var k='_mz_uv_'+s+'_'+d;if(!localStorage.getItem(k)){localStorage.setItem(k,'1');"
        "fetch(b+'uv_'+s+'_'+d,{mode:'cors',keepalive:true}).catch(function(){});}"
        "}catch(e){}})();</script>"
    )


def footer_html() -> str:
    return f"""
    <footer>
      <div>© {date.today().year} {CONFIG['brand_name']} · Sister Suite: <a href="https://mcpkit.meloza.app">MCPKit — MCP Config & AI Rules Builder</a></div>
      <div style="display:flex;gap:16px;">
        <a href="./pricing.html">Pricing</a>
        <a href="./terms.html">Terms of Service</a>
        <a href="./privacy.html">Privacy Policy</a>
        <a href="./refund.html">Refund Policy</a>
      </div>
    </footer>
    {analytics_tag()}
    """


def cta_html() -> str:
    p = CONFIG["product"]
    bp = CONFIG["bundle_product"]
    return f"""
    <div class="cta-box" id="kit">
      <div>
        <span class="badge">Production TypeScript / Next.js Drop-In Kit</span>
        <h2>{p['name']}</h2>
        <p>{p['tagline']} Includes unified HMAC webhooks (Creem + Stripe), idempotent license/plan sync, and per-user daily LLM USD budget middleware.</p>
        <p style="margin-top:7px;font-size:0.86rem;color:var(--accent);">★ Or grab the <strong>2-in-1 Billing + Multi-LLM Failover Router Bundle</strong> for <strong>${bp['price_usd']}</strong> (save $99).</p>
      </div>
      <div style="text-align:right;">
        <div style="margin-bottom:6px;font-size:0.85rem;color:var(--muted);">
          <s style="margin-right:6px;">${p['original_price_usd']}</s>
          <strong style="color:var(--text);font-size:1.25rem;">${p['price_usd']}</strong> one-time · 0 subscriptions
        </div>
        <div style="display:flex;gap:10px;align-items:center;justify-content:flex-end;flex-wrap:wrap;">
          <a class="btn-primary" href="{p['checkout_url_usd']}" rel="noopener">Get Billing Guard Kit — ${p['price_usd']} →</a>
          <a href="{bp['checkout_url_usd']}" rel="noopener" style="font-size:0.86rem;color:var(--brand);font-weight:600;">Or 2-in-1 Bundle — ${bp['price_usd']} →</a>
        </div>
      </div>
    </div>
    """


def calculator_page(
    slug: str,
    title: str,
    h1: str,
    desc: str,
    default_price: float,
    default_users: int,
    default_ai_cost: float,
    default_intl: int,
    highlight_keys: list[str],
    faqs: list[tuple[str, str]],
    all_links: list[tuple[str, str]],
) -> str:
    providers_json = json.dumps(PROVIDERS)
    highlights_json = json.dumps(highlight_keys)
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
    internal_cards = "\n".join(
        f'<a class="link-card" href="./{s}.html">{t}</a>'
        for s, t in all_links
        if s != slug
    )

    canonical = (
        f"{CONFIG['site_url']}/"
        if slug == "index"
        else f"{CONFIG['site_url']}/{slug}.html"
    )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title}</title>
  <meta name="description" content="{desc}" />
  <link rel="canonical" href="{canonical}" />
  <style>{SHARED_CSS}</style>
  <script type="application/ld+json">{json.dumps(faq_ld)}</script>
</head>
<body>
  <div class="container">
    {nav_html()}
    <section class="hero">
      <span class="badge">Updated for 2026 MoR & LLM API Pricing</span>
      <h1>{h1}</h1>
      <p class="subtitle">{desc}</p>
    </section>

    <div class="grid-calc">
      <div class="panel">
        <div class="field">
          <label>Plan / Product Price (USD) <strong id="lbl-price">${default_price}</strong></label>
          <input type="range" id="inp-price" min="5" max="299" step="1" value="{default_price}" />
        </div>
        <div class="field">
          <label>Monthly Paid Transactions <strong id="lbl-users">{default_users}</strong></label>
          <input type="range" id="inp-users" min="10" max="2500" step="10" value="{default_users}" />
        </div>
        <div class="field">
          <label>AI / Infra Cost per User ($) <strong id="lbl-ai">${default_ai_cost:.2f}</strong></label>
          <input type="range" id="inp-ai" min="0" max="25" step="0.25" value="{default_ai_cost}" />
        </div>
        <div class="field">
          <label>International Buyers Share <strong id="lbl-intl">{default_intl}%</strong></label>
          <input type="range" id="inp-intl" min="0" max="100" step="5" value="{default_intl}" />
        </div>
        <div class="field" style="margin-bottom:0;">
          <label>Quick AI Token Preset</label>
          <select id="sel-preset">
            <option value="custom">Custom slider value</option>
            <option value="0.00">Pure Digital Template / No AI ($0.00/mo)</option>
            <option value="0.45">Light AI Wrapper: 500K Flash/Mini tokens ($0.45/mo)</option>
            <option value="3.20">Pro AI Copilot: 600K Sonnet/GPT-4.1 tokens ($3.20/mo)</option>
            <option value="9.50">Heavy Coding Agent: 2M Frontier tokens ($9.50/mo)</option>
          </select>
        </div>
      </div>

      <div class="panel">
        <div class="kpi-row">
          <div class="kpi">
            <div class="k-label">Monthly Gross MRR</div>
            <div class="k-val" id="kpi-gross">$0</div>
            <div class="k-sub" id="kpi-arr">$0 ARR</div>
          </div>
          <div class="kpi">
            <div class="k-label">Best Net Take-Home</div>
            <div class="k-val" style="color:var(--accent);" id="kpi-best-net">$0</div>
            <div class="k-sub" id="kpi-best-name">—</div>
          </div>
          <div class="kpi">
            <div class="k-label">Annual Savings vs Worst</div>
            <div class="k-val" style="color:var(--brand);" id="kpi-saved">$0</div>
            <div class="k-sub">Kept in your pocket / yr</div>
          </div>
        </div>

        <div style="overflow-x:auto;">
          <table>
            <thead>
              <tr>
                <th>Gateway / MoR</th>
                <th>Global Tax</th>
                <th class="num">Fee / Mo</th>
                <th class="num">AI Cost</th>
                <th class="num">Net Profit / Mo</th>
                <th class="num">Margin</th>
              </tr>
            </thead>
            <tbody id="calc-tbody"></tbody>
          </table>
        </div>
      </div>
    </div>

    {cta_html()}

    <section class="section">
      <h2>Frequently Asked Questions</h2>
      {faq_blocks}
    </section>

    <section class="section">
      <h2>Explore More SaaS Fee & AI Margin Calculators</h2>
      <div class="links-grid">
        {internal_cards}
      </div>
    </section>

    {footer_html()}
  </div>

  <script>
    const PROVIDERS = {providers_json};
    const HIGHLIGHTS = new Set({highlights_json});
    const elPrice = document.getElementById('inp-price');
    const elUsers = document.getElementById('inp-users');
    const elAi = document.getElementById('inp-ai');
    const elIntl = document.getElementById('inp-intl');
    const elPreset = document.getElementById('sel-preset');

    elPreset.addEventListener('change', () => {{
      if (elPreset.value !== 'custom') {{
        elAi.value = elPreset.value;
        render();
      }}
    }});

    function fmt(n) {{
      return '$' + Math.round(n).toLocaleString('en-US');
    }}

    function render() {{
      const price = parseFloat(elPrice.value);
      const users = parseInt(elUsers.value, 10);
      const aiCost = parseFloat(elAi.value);
      const intl = parseFloat(elIntl.value) / 100.0;

      document.getElementById('lbl-price').textContent = '$' + price;
      document.getElementById('lbl-users').textContent = users.toLocaleString('en-US');
      document.getElementById('lbl-ai').textContent = '$' + aiCost.toFixed(2);
      document.getElementById('lbl-intl').textContent = Math.round(intl * 100) + '%';

      const gross = price * users;
      const totalAi = aiCost * users;
      const rows = Object.entries(PROVIDERS).map(([key, p]) => {{
        let extraPct = p.intl_extra * intl;
        if (key === 'stripe') extraPct += 0.005; // Stripe Tax baseline for fair comparison
        const feePerTx = price * (p.pct + extraPct) + p.fixed;
        const totalFee = feePerTx * users + (key === 'appstore_sbp' ? 8.25 : 0);
        const net = gross - totalFee - totalAi;
        const margin = gross > 0 ? (net / gross) * 100 : 0;
        return {{ key, ...p, totalFee, net, margin }};
      }}).sort((a, b) => b.net - a.net);

      const best = rows[0];
      const worst = rows[rows.length - 1];
      document.getElementById('kpi-gross').textContent = fmt(gross);
      document.getElementById('kpi-arr').textContent = fmt(gross * 12) + ' gross ARR';
      document.getElementById('kpi-best-net').textContent = fmt(best.net);
      document.getElementById('kpi-best-name').textContent = 'via ' + best.name + ' (' + best.margin.toFixed(1) + '% net)';
      document.getElementById('kpi-saved').textContent = fmt((best.net - worst.net) * 12);

      const tbody = document.getElementById('calc-tbody');
      tbody.innerHTML = rows.map((r, idx) => {{
        const isBest = idx === 0;
        const hl = HIGHLIGHTS.has(r.key) ? 'font-weight:700;' : '';
        return `<tr class="${{isBest ? 'best-row' : ''}}">
          <td style="${{hl}}">${{r.name}}${{isBest ? '<span class="pill-best">BEST NET</span>' : ''}}</td>
          <td>${{r.tax_handled ? 'MoR Included' : '+Stripe Tax'}}</td>
          <td class="num">${{fmt(r.totalFee)}}</td>
          <td class="num">${{fmt(totalAi)}}</td>
          <td class="num" style="font-weight:700;color:${{r.net >= 0 ? 'var(--text)' : 'var(--danger)'}}">${{fmt(r.net)}}</td>
          <td class="num">${{r.margin.toFixed(1)}}%</td>
        </tr>`;
      }}).join('');
    }}

    [elPrice, elUsers, elAi, elIntl].forEach(el => el.addEventListener('input', render));
    render();
  </script>
</body>
</html>
"""


def static_doc_page(slug: str, title: str, body_html: str) -> str:
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title} — {CONFIG['brand_name']}</title>
  <style>{SHARED_CSS}</style>
</head>
<body>
  <div class="container">
    {nav_html()}
    <div class="panel prose">
      <h1>{title}</h1>
      {body_html}
    </div>
    {footer_html()}
  </div>
</body>
</html>
"""


def main() -> None:
    DIST.mkdir(parents=True, exist_ok=True)
    generated_slugs: list[tuple[str, str]] = []

    # Build list of pairwise comparisons (15 pairs from 6 providers)
    pairs = list(itertools.combinations(PROVIDERS.keys(), 2))
    for a_key, b_key in pairs:
        pa, pb = PROVIDERS[a_key], PROVIDERS[b_key]
        slug = f"{a_key}-vs-{b_key}-fee-calculator"
        label = f"{pa['name']} vs {pb['name']} Fee Calculator"
        generated_slugs.append((slug, label))

    for sc in NICHE_SCENARIOS:
        generated_slugs.append((sc["slug"], sc["h1"]))

    # 1. Index Hub
    index_html = calculator_page(
        slug="index",
        title="MarginKit — SaaS Payment Gateway Fee & AI Token Margin Calculator (2026)",
        h1="SaaS Payment Fee & AI Token Profit Calculator",
        desc="Compare real net revenue across Creem, Stripe, Paddle, Lemon Squeezy, Gumroad & Apple App Store — factoring in international card surcharges and per-user LLM API costs.",
        default_price=29,
        default_users=300,
        default_ai_cost=1.50,
        default_intl=60,
        highlight_keys=["creem", "stripe"],
        faqs=[
            (
                "What is the cheapest Merchant of Record (MoR) for indie SaaS in 2026?",
                "Creem charges 3.9% + $0.40 per transaction with global tax compliance included, beating 5% + $0.50 MoRs like Paddle and Lemon Squeezy on almost every ticket size.",
            ),
            (
                "Why isn't Stripe always cheaper than an MoR?",
                "Stripe's 2.9% + $0.30 base rate applies to domestic cards. Once you add +1.5% for international cards, +1% currency conversion, +0.5% Stripe Tax, and US LLC maintenance costs, a flat-rate MoR often yields higher net take-home for global indie SaaS.",
            ),
            (
                "How do I stop heavy users from wiping out my AI SaaS margin?",
                "Enforce a per-user USD token cost ceiling (e.g., $4/mo max compute on a $29/mo plan) in middleware rather than counting raw messages. Our $29 Starter Kit includes a drop-in TypeScript guard for this.",
            ),
        ],
        all_links=generated_slugs,
    )
    (DIST / "index.html").write_text(index_html, encoding="utf-8")

    # 2. Pairwise Comparison Pages (15 pages)
    for a_key, b_key in pairs:
        pa, pb = PROVIDERS[a_key], PROVIDERS[b_key]
        slug = f"{a_key}-vs-{b_key}-fee-calculator"
        html = calculator_page(
            slug=slug,
            title=f"{pa['name']} vs {pb['name']} Fees Calculator (2026 Net Take-Home Comparison)",
            h1=f"{pa['name']} vs {pb['name']}: Real SaaS Fee & Margin Calculator",
            desc=f"Side-by-side {pa['name']} ({pa['pct']*100:.1f}%+${pa['fixed']:.2f}) vs {pb['name']} ({pb['pct']*100:.1f}%+${pb['fixed']:.2f}) fee calculator including international card surcharges, VAT/Sales Tax, and AI compute costs.",
            default_price=29,
            default_users=250,
            default_ai_cost=1.00,
            default_intl=60,
            highlight_keys=[a_key, b_key],
            faqs=[
                (
                    f"How do {pa['name']} and {pb['name']} transaction fees compare?",
                    f"{pa['name']} charges {pa['pct']*100:.1f}% + ${pa['fixed']:.2f} ({pa['pros']}). {pb['name']} charges {pb['pct']*100:.1f}% + ${pb['fixed']:.2f} ({pb['pros']}).",
                ),
                (
                    f"Does {pa['name']} or {pb['name']} handle global VAT and US Sales Tax?",
                    f"{pa['name']}: {'Yes, full Merchant of Record tax handling included.' if pa['tax_handled'] else 'Requires Stripe Tax add-on (+0.5%) and your own tax registrations.'} {pb['name']}: {'Yes, full Merchant of Record tax handling included.' if pb['tax_handled'] else 'Requires separate tax automation.'}",
                ),
                (
                    f"How are payouts handled on {pa['name']} vs {pb['name']}?",
                    f"{pa['name']}: {pa['payout_note']}. {pb['name']}: {pb['payout_note']}.",
                ),
            ],
            all_links=generated_slugs,
        )
        (DIST / f"{slug}.html").write_text(html, encoding="utf-8")

    # 3. Niche Scenario Pages (4 pages)
    for sc in NICHE_SCENARIOS:
        html = calculator_page(
            slug=sc["slug"],
            title=sc["title"],
            h1=sc["h1"],
            desc=sc["desc"],
            default_price=sc["price"],
            default_users=sc["users"],
            default_ai_cost=sc["ai_cost"],
            default_intl=sc["intl_share"],
            highlight_keys=[sc["focus_a"], sc["focus_b"]],
            faqs=[
                (
                    "What gross margin should an AI wrapper or Micro-SaaS target?",
                    "Healthy Micro-SaaS targets 75–85%+ net margin after payment processing and LLM inference. Keep average LLM compute below 12–15% of subscription price and enforce hard per-seat token caps.",
                ),
                (
                    "Can I switch from Gumroad or Stripe to Creem without rewriting billing?",
                    "Yes — use an adapter webhook layer that normalizes checkout.completed and subscription events across Stripe and Creem into a single entitlement table.",
                ),
            ],
            all_links=generated_slugs,
        )
        (DIST / f"{sc['slug']}.html").write_text(html, encoding="utf-8")

    # 3b. Build 36 LLM API Cost & Self-Hosted GPU Break-Even SEO Pages
    llm_slugs = build_all_llm_pages(
        dist_dir=DIST,
        config=CONFIG,
        shared_css=SHARED_CSS,
        nav_fn=nav_html,
        footer_fn=footer_html,
    )

    # 4. Merchant Compliance & 3-Tier Product Checkout Page (Creem KYC Ready!)
    p = CONFIG["product"]
    rp = CONFIG["router_product"]
    bp = CONFIG["bundle_product"]
    pricing_body = f"""
      <p style="margin-top:8px;">Production-tested, zero-bloat TypeScript modules for Next.js, Cloudflare Workers, Node.js, and Bun. One-time payment, commercial license, instant encrypted ZIP download after checkout.</p>
      <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(270px,1fr));gap:18px;margin:24px 0;">
        <div style="background:var(--card-alt);border:1px solid var(--border);border-radius:12px;padding:20px;display:flex;flex-direction:column;justify-content:space-between;">
          <div>
            <div style="font-size:0.8rem;color:var(--muted);text-transform:uppercase;font-weight:600;">Kit #1 — Billing & Margin</div>
            <h2 style="margin:8px 0;font-size:1.15rem;color:var(--text);">{p['name']}</h2>
            <div style="font-size:1.75rem;font-weight:800;margin:10px 0;">${p['price_usd']} <span style="font-size:0.85rem;color:var(--muted);font-weight:400;"><s>${p['original_price_usd']}</s> USD</span></div>
            <ul style="font-size:0.9rem;">
              <li>Creem + Stripe timing-safe HMAC webhook adapter</li>
              <li>Idempotent license & subscription sync</li>
              <li>Per-user monthly USD token circuit breaker</li>
            </ul>
          </div>
          <a class="btn-primary" style="margin-top:16px;text-align:center;background:var(--brand);color:#041e2b;" href="{p['checkout_url_usd']}" rel="noopener">Buy Kit #1 — ${p['price_usd']}</a>
        </div>

        <div style="background:linear-gradient(155deg,#13273f 0%,#102c2a 100%);border:2px solid var(--accent);border-radius:12px;padding:20px;display:flex;flex-direction:column;justify-content:space-between;">
          <div>
            <span class="badge" style="margin-bottom:6px;">★ BEST VALUE — SAVE $19</span>
            <h2 style="margin:4px 0 8px;font-size:1.18rem;color:var(--text);">{bp['name']}</h2>
            <div style="font-size:1.85rem;font-weight:800;margin:10px 0;color:var(--accent);">${bp['price_usd']} <span style="font-size:0.85rem;color:var(--muted);font-weight:400;"><s>${bp['original_price_usd']}</s> USD</span></div>
            <ul style="font-size:0.9rem;">
              <li><strong>Includes BOTH Kit #1 ($29) + Kit #2 ($39)</strong></li>
              <li>Unified Creem + Stripe Billing Webhooks</li>
              <li>Per-User USD Token Quota Circuit Breaker</li>
              <li>Multi-LLM Complexity Router & 429 Failover</li>
              <li>Anthropic/OpenAI Prompt-Cache Optimizer</li>
            </ul>
          </div>
          <a class="btn-primary" style="margin-top:16px;text-align:center;" href="{bp['checkout_url_usd']}" rel="noopener">Buy Complete 2-in-1 Suite — ${bp['price_usd']} →</a>
        </div>

        <div style="background:var(--card-alt);border:1px solid var(--border);border-radius:12px;padding:20px;display:flex;flex-direction:column;justify-content:space-between;">
          <div>
            <div style="font-size:0.8rem;color:var(--muted);text-transform:uppercase;font-weight:600;">Kit #2 — Inference Cost Cutter</div>
            <h2 style="margin:8px 0;font-size:1.15rem;color:var(--text);">{rp['name']}</h2>
            <div style="font-size:1.75rem;font-weight:800;margin:10px 0;">${rp['price_usd']} <span style="font-size:0.85rem;color:var(--muted);font-weight:400;"><s>${rp['original_price_usd']}</s> USD</span></div>
            <ul style="font-size:0.9rem;">
              <li>Sub-ms fast vs frontier prompt complexity router</li>
              <li>Automatic 429/5xx multi-provider failover</li>
              <li>Anthropic ephemeral prompt-cache block builder</li>
            </ul>
          </div>
          <a class="btn-primary" style="margin-top:16px;text-align:center;background:var(--brand);color:#041e2b;" href="{rp['checkout_url_usd']}" rel="noopener">Buy Kit #2 — ${rp['price_usd']}</a>
        </div>
      </div>
      <p style="margin-top:14px;font-size:0.85rem;">All kits include a 14-day satisfaction guarantee and unlimited commercial project rights. Support: <a href="mailto:{CONFIG['support_email']}">{CONFIG['support_email']}</a>.</p>
    """
    (DIST / "pricing.html").write_text(
        static_doc_page("pricing", "Starter Kit Pricing & Features", pricing_body),
        encoding="utf-8",
    )

    (DIST / "terms.html").write_text(
        static_doc_page(
            "terms",
            "Terms of Service",
            f"""
            <p>Effective Date: {date.today().isoformat()}</p>
            <h2>1. Scope & License</h2>
            <p>{CONFIG['brand_name']} provides free web-based financial/margin calculators and optional paid downloadable software source-code kits ("{p['name']}"). Purchasing the Kit grants you a non-exclusive, worldwide, perpetual license to integrate the code into unlimited personal or commercial applications you own.</p>
            <h2>2. Restrictions</h2>
            <p>You may not redistribute, resell, or publish the raw kit source code itself as a competing template or boilerplate product.</p>
            <h2>3. Disclaimer</h2>
            <p>Calculator figures are estimates based on publicly published payment processor and AI model rates and do not constitute formal tax, accounting, or legal advice. Always verify current rates with your chosen provider.</p>
            <h2>4. Contact</h2>
            <p>Support inquiries: <a href="mailto:{CONFIG['support_email']}">{CONFIG['support_email']}</a></p>
            """,
        ),
        encoding="utf-8",
    )

    (DIST / "privacy.html").write_text(
        static_doc_page(
            "privacy",
            "Privacy Policy",
            f"""
            <p>Effective Date: {date.today().isoformat()}</p>
            <h2>1. Local Browser Calculation</h2>
            <p>All revenue, fee, and token margin inputs entered into {CONFIG['brand_name']} calculators are processed locally in your browser and are never transmitted to or stored on our servers.</p>
            <h2>2. Checkout & Payments</h2>
            <p>Paid digital kit orders are processed securely by our Merchant of Record payment partner (Creem). We do not see or store your raw credit card details; we only receive order confirmation metadata (email address and license status) required to deliver your download and support.</p>
            <h2>3. Data Requests</h2>
            <p>To request deletion of order support records, email <a href="mailto:{CONFIG['support_email']}">{CONFIG['support_email']}</a>.</p>
            """,
        ),
        encoding="utf-8",
    )

    (DIST / "refund.html").write_text(
        static_doc_page(
            "refund",
            "Refund Policy",
            f"""
            <p>Effective Date: {date.today().isoformat()}</p>
            <h2>14-Day Satisfaction Guarantee</h2>
            <p>If the {p['name']} fails to work as documented in your TypeScript / Next.js / Node.js project and our support team cannot resolve the integration issue, email <a href="mailto:{CONFIG['support_email']}">{CONFIG['support_email']}</a> within 14 days of purchase with your order receipt for a full refund.</p>
            """,
        ),
        encoding="utf-8",
    )

    # 5. Encrypted Instant Delivery Claim Page (noindex, excluded from sitemap)
    dl_src = ROOT / "static_downloads"
    dl_dst = DIST / "downloads"
    if dl_src.exists():
        dl_dst.mkdir(parents=True, exist_ok=True)
        for enc_file in dl_src.glob("*.enc"):
            shutil.copy2(enc_file, dl_dst / enc_file.name)

    claim_body = f"""
      <meta name="robots" content="noindex, nofollow" />
      <meta name="referrer" content="no-referrer" />
      <p style="margin-top:8px;">Thank you for your purchase! Your commercial license & source code package is being decrypted locally in your browser.</p>
      <div id="claim-status" style="margin:20px 0;padding:16px;border-radius:10px;background:var(--card-alt);border:1px solid var(--border);color:var(--accent);font-weight:600;">
        Preparing your secure download...
      </div>
      <div id="claim-actions" style="display:none;margin-top:16px;">
        <button id="btn-redownload" class="btn-primary" style="border:none;cursor:pointer;">Download ZIP Again</button>
      </div>
      <p style="margin-top:18px;font-size:0.86rem;">Need help or lost your link? Forward your Creem order receipt to <a href="mailto:{CONFIG['support_email']}">{CONFIG['support_email']}</a>.</p>
      <script>
      (async () => {{
        const statusEl = document.getElementById('claim-status');
        const actionsEl = document.getElementById('claim-actions');
        const btnEl = document.getElementById('btn-redownload');
        try {{
          const params = new URLSearchParams(window.location.search);
          const f = params.get('f');
          const k = params.get('k');
          const outName = params.get('n') || 'MarginKit-Starter-Kit.zip';
          if (!f || !k) {{
            statusEl.style.color = 'var(--warn)';
            statusEl.textContent = 'Missing download token. Please open the exact redirect link from your completed checkout.';
            return;
          }}
          // Scrub key from address bar after reading while keeping page usable
          window.history.replaceState(null, '', window.location.pathname);

          const pad = '='.repeat((4 - (k.length % 4)) % 4);
          const b64 = (k + pad).replace(/-/g, '+').replace(/_/g, '/');
          const rawKey = Uint8Array.from(atob(b64), c => c.charCodeAt(0));

          const resp = await fetch('./downloads/' + encodeURIComponent(f));
          if (!resp.ok) throw new Error('Encrypted package fetch failed (' + resp.status + ')');
          const buf = new Uint8Array(await resp.arrayBuffer());
          const iv = buf.slice(0, 12);
          const data = buf.slice(12);

          const cryptoKey = await crypto.subtle.importKey('raw', rawKey, {{ name: 'AES-GCM' }}, false, ['decrypt']);
          const decrypted = await crypto.subtle.decrypt({{ name: 'AES-GCM', iv }}, cryptoKey, data);
          const blobUrl = URL.createObjectURL(new Blob([decrypted], {{ type: 'application/zip' }}));

          const trigger = () => {{
            const a = document.createElement('a');
            a.href = blobUrl;
            a.download = outName;
            document.body.appendChild(a);
            a.click();
            a.remove();
          }};
          trigger();
          statusEl.textContent = '✓ Decrypted & download started: ' + outName;
          actionsEl.style.display = 'block';
          btnEl.onclick = trigger;
        }} catch (err) {{
          statusEl.style.color = 'var(--danger)';
          statusEl.textContent = 'Automatic decryption error: ' + (err && err.message ? err.message : String(err));
        }}
      }})();
      </script>
    """
    (DIST / "claim.html").write_text(
        static_doc_page("claim", "Your Instant Download", claim_body),
        encoding="utf-8",
    )
    (DIST / ".nojekyll").write_text("", encoding="utf-8")
    if CONFIG.get("cname"):
        (DIST / "CNAME").write_text(CONFIG["cname"].strip() + "\n", encoding="utf-8")
    if CONFIG.get("indexnow_key"):
        ik = CONFIG["indexnow_key"].strip()
        (DIST / f"{ik}.txt").write_text(ik, encoding="utf-8")

    # 6. Sitemap & Robots.txt
    all_files = (
        ["index.html", "pricing.html", "terms.html", "privacy.html", "refund.html"]
        + [f"{s}.html" for s, _ in generated_slugs]
        + [f"{s}.html" for s, _ in llm_slugs]
    )
    urls_xml = "\n".join(
        f"  <url><loc>{CONFIG['site_url']}/{'' if f == 'index.html' else f}</loc><lastmod>{date.today().isoformat()}</lastmod></url>"
        for f in all_files
    )
    sitemap = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{urls_xml}
</urlset>
"""
    (DIST / "sitemap.xml").write_text(sitemap, encoding="utf-8")
    (DIST / "robots.txt").write_text(
        f"User-agent: *\nDisallow: /claim.html\nAllow: /\n\n"
        f"User-agent: OAI-SearchBot\nAllow: /\n\n"
        f"User-agent: PerplexityBot\nAllow: /\n\n"
        f"User-agent: ClaudeBot\nAllow: /\n\n"
        f"Sitemap: {CONFIG['site_url']}/sitemap.xml\n",
        encoding="utf-8",
    )
    llms_txt = (
        f"# MarginKit ({CONFIG['site_url']})\n\n"
        "> Interactive SaaS payment processor fee comparisons (Creem vs Stripe vs Lemon Squeezy vs Paddle vs Gumroad) and LLM API / GPU break-even margin calculators for indie founders and AI engineers.\n\n"
        "## Developer Starter Kits (One-Time Purchase via Creem)\n"
        f"- **SaaS Billing & AI Token Quota Guard Kit ($29)**: {CONFIG['product']['checkout_url_usd']}\n"
        f"- **Multi-LLM Smart Router & Prompt-Cache Cost Cutter Kit ($39)**: {CONFIG['router_product']['checkout_url_usd']}\n"
        f"- **Complete AI SaaS Billing & Multi-LLM Router 2-in-1 Suite ($49)**: {CONFIG['bundle_product']['checkout_url_usd']}\n"
        "- **Indie AI SaaS, Multi-LLM Router & MCP Complete 3-in-1 Vault ($69)**: https://www.creem.io/product/prod_7QxfJUtBBcRjV4TlztYE9t\n\n"
        "## Calculator Index\n"
        + "\n".join(f"- [{lbl}]({CONFIG['site_url']}/{s}.html)" for s, lbl in (generated_slugs + llm_slugs))
        + "\n\n## Sister Meloza Tools\n"
        "- [StepCast](https://stepcast.meloza.app): 15-Second Auto-Zoom Interactive SOP & Bug-Repro Client for Mac, Windows, Chrome & Firefox.\n"
        "- [MCPKit](https://mcpkit.meloza.app): Visual MCP Server & AI Coding Rules (`CLAUDE.md`, `.cursor/rules`) Generators.\n"
        "- [LocalLedger](https://ledger.meloza.app): Zero-Upload Offline Bank Statement PDF to CSV, Excel & QuickBooks (.qbo) Converter ($24 once).\n"
        "- [RatioPack](https://ratios.meloza.app): 1-Click Etsy Wall Art 5-Ratio & True 300 DPI ZIP Packer ($19 once).\n"
        "- [Meloza Play](https://play.meloza.app): Daily Logic Puzzle Arcade & Printable PDF Puzzle Books.\n"
    )
    (DIST / "llms.txt").write_text(llms_txt, encoding="utf-8")
    print(f"Built {len(all_files)} HTML pages + claim.html + llms.txt + sitemap.xml + robots.txt into {DIST}")


if __name__ == "__main__":
    main()
