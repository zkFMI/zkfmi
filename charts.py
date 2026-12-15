"""Inline executive SVG diagrams for zkfmi.com (EN and JA). Zero external dependencies."""
from html import escape


def netting_example(lang):
    ja = lang == "ja"
    t = {
        "title": "総額 2,800 万ドルの 3 社間支払を 200 万ドルの 1 回送金へ圧縮する例" if ja else "Example: Compressing $28M in gross payables into one $2M net transfer",
        "before_k": "従来の個別決済（グロス決済）" if ja else "WITHOUT NETTING (GROSS SETTLEMENT)",
        "before_tot": "必要キャッシュ総額: $28M（3 回送金）" if ja else "Total cash needed: $28M across 3 transfers",
        "mid_k": "zkFMI 秘匿ネッティング" if ja else "zkFMI PRIVATE NETTING",
        "mid_s": "93% 圧縮" if ja else "93% less cash",
        "after_k": "zkFMI 一括同時決済（ネット決済）" if ja else "WITH zkFMI (ATOMIC NET SETTLEMENT)",
        "after_tot": "実移動額: わずか $2M（1 回送金）" if ja else "Actual cash moved: just $2M in 1 transfer",
        "a": "A 社" if ja else "Company A",
        "b": "B 社" if ja else "Company B",
        "c": "C 社" if ja else "Company C",
        "b_zero": "B 社: 差引 $0（送金不要）" if ja else "Company B: $0 net (no transfer)",
        "a_to_c": "A 社 → C 社: $2M のみ" if ja else "Company A → Company C: $2M only",
        "cap": "各社の個別請求書や取引相手関係は外部に公開されず、完全に釣り合う場合はオンチェーン送金 $0 で確定します。" if ja else "Individual invoices and counterparty links stay private. If a loop balances 100%, zero on-chain transfers are needed.",
    }
    return f'''<figure class="fig"><svg class="chart" viewBox="0 0 1050 226" role="img" aria-label="{escape(t['title'])}">
  <!-- Left box: Gross -->
  <rect x="0" y="10" width="430" height="176" rx="12" fill="var(--bg)" stroke="var(--line-2)" stroke-width="1.2"/>
  <rect x="0" y="10" width="430" height="4" rx="2" fill="var(--accent-2)"/>
  <text x="20" y="38" font-size="10.5" fill="var(--accent-2)" letter-spacing="1.1">{escape(t['before_k'])}</text>
  <rect x="24" y="60" width="102" height="36" rx="8" fill="var(--bg-2)" stroke="var(--line-2)"/>
  <text x="75" y="83" text-anchor="middle" font-size="13" font-weight="600" fill="var(--fg)" font-family="var(--sans)">{escape(t['a'])}</text>
  <rect x="304" y="60" width="102" height="36" rx="8" fill="var(--bg-2)" stroke="var(--line-2)"/>
  <text x="355" y="83" text-anchor="middle" font-size="13" font-weight="600" fill="var(--fg)" font-family="var(--sans)">{escape(t['b'])}</text>
  <rect x="164" y="122" width="102" height="36" rx="8" fill="var(--bg-2)" stroke="var(--line-2)"/>
  <text x="215" y="145" text-anchor="middle" font-size="13" font-weight="600" fill="var(--fg)" font-family="var(--sans)">{escape(t['c'])}</text>
  <path d="M130 78 H298 m-6 -5 l6 5 l-6 5" fill="none" stroke="var(--accent-2)" stroke-width="1.6"/>
  <text x="215" y="70" text-anchor="middle" font-size="11.5" font-weight="600" fill="var(--accent-2)">$10M</text>
  <path d="M332 98 L272 132 m9 1 l-9 -1 l4 -8" fill="none" stroke="var(--accent-2)" stroke-width="1.6"/>
  <text x="322" y="132" text-anchor="middle" font-size="11.5" font-weight="600" fill="var(--accent-2)">$10M</text>
  <path d="M160 132 L98 98 m4 8 l-4 -8 l9 -1" fill="none" stroke="var(--accent-2)" stroke-width="1.6"/>
  <text x="108" y="132" text-anchor="middle" font-size="11.5" font-weight="600" fill="var(--accent-2)">$8M</text>
  <text x="20" y="176" font-size="12" fill="var(--fg-2)" font-family="var(--sans)">{escape(t['before_tot'])}</text>

  <!-- Center pill -->
  <path d="M446 98 H598 m-7 -6 l7 6 l-7 6" fill="none" stroke="var(--accent)" stroke-width="2"/>
  <rect x="458" y="64" width="128" height="24" rx="12" fill="var(--bg-2)" stroke="var(--accent)"/>
  <text x="522" y="80" text-anchor="middle" font-size="11" font-weight="700" fill="var(--accent)" font-family="var(--sans)">{escape(t['mid_s'])}</text>
  <text x="522" y="122" text-anchor="middle" font-size="10" fill="var(--fg-3)" letter-spacing="0.8">{escape(t['mid_k'])}</text>

  <!-- Right box: Net -->
  <rect x="614" y="10" width="436" height="176" rx="12" fill="var(--bg)" stroke="var(--accent)" stroke-width="1.4"/>
  <rect x="614" y="10" width="436" height="4" rx="2" fill="var(--accent)"/>
  <text x="634" y="38" font-size="10.5" fill="var(--accent)" letter-spacing="1.1">{escape(t['after_k'])}</text>
  <rect x="638" y="68" width="110" height="40" rx="8" fill="var(--bg-2)" stroke="var(--accent)"/>
  <text x="693" y="93" text-anchor="middle" font-size="13.5" font-weight="700" fill="var(--fg)" font-family="var(--sans)">{escape(t['a'])}</text>
  <path d="M754 88 H906 m-7 -6 l7 6 l-7 6" fill="none" stroke="var(--accent)" stroke-width="2.2"/>
  <text x="830" y="78" text-anchor="middle" font-size="13" font-weight="700" fill="var(--accent)">$2M</text>
  <rect x="914" y="68" width="110" height="40" rx="8" fill="var(--bg-2)" stroke="var(--accent)"/>
  <text x="969" y="93" text-anchor="middle" font-size="13.5" font-weight="700" fill="var(--fg)" font-family="var(--sans)">{escape(t['c'])}</text>
  <rect x="638" y="124" width="386" height="28" rx="6" fill="var(--bg-2)" stroke="var(--line)"/>
  <text x="831" y="142" text-anchor="middle" font-size="11.5" fill="var(--fg-2)" font-family="var(--sans)">{escape(t['b_zero'])} · {escape(t['a_to_c'])}</text>
  <text x="634" y="176" font-size="12" font-weight="600" fill="var(--accent)" font-family="var(--sans)">{escape(t['after_tot'])}</text>

  <text x="0" y="212" font-size="11.5" fill="var(--fg-3)" font-family="var(--sans)">{escape(t['cap'])}</text>
</svg></figure>'''


def vault_netting_flow(lang):
    ja = lang == "ja"
    t = {
        "title": "既存カストディ口座間で完結する 3 ステップの USDC・EURC 多者間ネッティング" if ja else "Three-Step Multilateral USDC and EURC Netting Across Custody Vaults",
        "s1_k": "1. 秘匿ネッティング" if ja else "1. PRIVATE NETTING",
        "s1_t": "取引を伏せたまま差引額を算出" if ja else "Calculate Net Balances Privately",
        "s1_l1": "確定済みの支払予定を暗号化して入力" if ja else "Submit encrypted confirmed payables",
        "s1_l2": "相手先や個別金額を明かさず多者間相殺" if ja else "Offset loops without revealing trades",
        "s1_l3": "貸借一致の暗号証明を添えて出力" if ja else "Attach mathematical proof of balance",
        "s2_k": "2. 自社カストディで署名" if ja else "2. YOUR VAULT SIGNS",
        "s2_t": "Taurus / Sygnum / Fireblocks / Safe",
        "s2_l1": "自社の管理ルールで差引支払額を確認" if ja else "Your vault checks policy and net total",
        "s2_l2": "自社が支払う差引純額のみを個別承認" if ja else "Approve only your single net payment",
        "s2_l3": "EIP-3009・EIP-712・ERC-1271 対応" if ja else "Supports EIP-3009, EIP-712 & ERC-1271",
        "s3_k": "3. 一括同時決済" if ja else "3. ONE ATOMIC TRANSFER",
        "s3_t": "口座間で直接・同時に決済完了" if ja else "Direct Vault-to-Vault Settlement",
        "s3_l1": "ETH・Avalanche・Base で一括送金" if ja else "All net payments settle in one step",
        "s3_l2": "中継コントラクトの保管残高は常時ゼロ" if ja else "Router holds 0.00 balance & zero keys",
        "s3_l3": "複数の独立ノードでブロック確定を確認" if ja else "Confirmed across independent RPC nodes",
        "cap": "貸借が 100% 相殺される場合はオンチェーン送金を行わず、耐量子署名付きの決済完了確認書を発行して会計・監査照合を完結します。" if ja else "When a loop cancels out 100%, no blockchain transfer is sent. Participants receive a signed post-quantum confirmation for audit.",
    }
    boxes = [
        (0, "var(--accent-2)", t["s1_k"], t["s1_t"], [t["s1_l1"], t["s1_l2"], t["s1_l3"]]),
        (360, "var(--accent-3)", t["s2_k"], t["s2_t"], [t["s2_l1"], t["s2_l2"], t["s2_l3"]]),
        (720, "var(--accent)", t["s3_k"], t["s3_t"], [t["s3_l1"], t["s3_l2"], t["s3_l3"]]),
    ]
    parts = [f'<figure class="fig"><svg class="chart" viewBox="0 0 1050 232" role="img" aria-label="{escape(t["title"])}">']
    for i, (x, color, k, ttl, lines) in enumerate(boxes):
        parts.append(f'<rect x="{x}" y="12" width="330" height="176" rx="12" fill="var(--bg)" stroke="var(--line-2)" stroke-width="1.2"/>')
        parts.append(f'<rect x="{x}" y="12" width="330" height="4" rx="2" fill="{color}"/>')
        parts.append(f'<text x="{x+20}" y="44" font-size="10.5" fill="{color}" letter-spacing="1.2">{escape(k)}</text>')
        parts.append(f'<text x="{x+20}" y="74" font-size="15" font-weight="700" fill="var(--fg)" font-family="var(--sans)">{escape(ttl)}</text>')
        for j, ln in enumerate(lines):
            parts.append(f'<text x="{x+20}" y="{108 + j*24}" font-size="12" fill="var(--fg-2)" font-family="var(--sans)">• {escape(ln)}</text>')
        if i < 2:
            ax = x + 334
            parts.append(f'<path d="M{ax} 100 H{ax+20} m-6 -5 l6 5 l-6 5" fill="none" stroke="var(--fg-3)" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>')
    parts.append(f'<text x="0" y="216" font-size="11.5" fill="var(--fg-3)" font-family="var(--sans)">{escape(t["cap"])}</text>')
    parts.append('</svg></figure>')
    return "".join(parts)


def fmi_spine(lang):
    ja = lang == "ja"
    layers = [
        ("1. 参加適格性" if ja else "1. ELIGIBILITY", "DeKYX", "身元を秘匿した適格性確認" if ja else "Private KYB & Rule Checks", "var(--accent-3)"),
        ("2. 秘匿取引市場" if ja else "2. PRIVATE MARKETS", "QOMM / OCLOB", "注文を伏せた見積・板照合" if ja else "Confidential Quotes & Orders", "var(--accent-2)"),
        ("3. 清算・ネッティング" if ja else "3. CLEARING & NETTING", "DeCCP / EVM", "多者間相殺・証拠金・USDC" if ja else "Netting, Margin & USDC/EURC", "var(--accent-3)"),
        ("4. 最終決済" if ja else "4. FINAL SETTLEMENT", "zkPI / DeFMI", "同時受渡（DvP）と原簿照合" if ja else "Atomic DvP & Register Sync", "var(--accent)"),
    ]
    spine = "4 つの層を暗号証明でつなぎ、どの工程でも取引金額・価格・相手先を外部に見せません" if ja else "Encrypted commitments and post-quantum proofs connect all four layers without exposing trade sizes or prices"
    parts = [f'<figure class="fig"><svg class="chart" viewBox="0 0 1050 205" role="img" aria-label="{escape(spine)}">']
    parts.append('<line x1="60" y1="30" x2="990" y2="30" stroke="var(--accent)" stroke-width="1.8" stroke-dasharray="5 5"/>')
    parts.append(f'<text x="525" y="18" text-anchor="middle" font-size="11.5" fill="var(--accent)" font-family="var(--sans)">{escape(spine)}</text>')
    for i, (k, ttl, sub, color) in enumerate(layers):
        x = i * 268
        cx = x + 122
        parts.append(f'<line x1="{cx}" y1="30" x2="{cx}" y2="62" stroke="{color}" stroke-width="1.5"/>')
        parts.append(f'<circle cx="{cx}" cy="30" r="5" fill="{color}"/>')
        parts.append(f'<rect x="{x}" y="62" width="244" height="126" rx="12" fill="var(--bg)" stroke="var(--line-2)" stroke-width="1.2"/>')
        parts.append(f'<rect x="{x}" y="62" width="244" height="4" rx="2" fill="{color}"/>')
        parts.append(f'<text x="{x+18}" y="94" font-size="10" fill="{color}" letter-spacing="1.2">{escape(k)}</text>')
        parts.append(f'<text x="{x+18}" y="126" font-size="17" font-weight="700" fill="var(--fg)" font-family="var(--sans)">{escape(ttl)}</text>')
        parts.append(f'<text x="{x+18}" y="156" font-size="12" fill="var(--fg-2)" font-family="var(--sans)">{escape(sub)}</text>')
        if i < 3:
            ax = x + 247
            parts.append(f'<path d="M{ax} 125 H{ax+16} m-5 -4 l5 4 l-5 4" fill="none" stroke="var(--fg-3)" stroke-width="1.6"/>')
    parts.append('</svg></figure>')
    return "".join(parts)


def all_charts(lang):
    return {
        "netting_example": netting_example(lang),
        "vault_netting_flow": vault_netting_flow(lang),
        "fmi_spine": fmi_spine(lang),
    }
