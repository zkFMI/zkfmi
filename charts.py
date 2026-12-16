"""Inline executive SVG diagrams for zkfmi.com (EN and JA). Zero external dependencies."""
from html import escape


def netting_example(lang):
    ja = lang == "ja"
    t = {
        "title": "相殺前送金総額 $28M を差引決済額 $2M へ圧縮する例" if ja else "Example: Compressing $28M gross payment volume into one $2M net transfer",
        "before_k": "相殺前の個別送金（グロス）" if ja else "WITHOUT NETTING (GROSS VOLUME)",
        "before_tot": "相殺前の送金総額: $28M（3 回送金）" if ja else "Gross payment volume: $28M across 3 transfers",
        "mid_k": "DeCCP 多者間ネッティング" if ja else "DeCCP MULTILATERAL NETTING",
        "mid_s": "送金総額 約93%削減" if ja else "93% lower transfer volume",
        "after_k": "相殺後の差引決済（ネット）" if ja else "WITH DeCCP (NET SETTLEMENT)",
        "after_tot": "差引決済額: $2M（1 回送金）" if ja else "Net settlement amount: $2M in 1 transfer",
        "a": "A 社" if ja else "Company A",
        "b": "B 社" if ja else "Company B",
        "c": "C 社" if ja else "Company C",
        "b_zero": "B 社: 差引 $0（送金不要）" if ja else "Company B: $0 net (no transfer)",
        "a_to_c": "A 社 → C 社: $2M のみ" if ja else "Company A → Company C: $2M only",
        "cap": "決済側には差引送金額を渡します。元の債務情報の可視範囲は清算構成によって異なり、完全相殺時はオンチェーン送金 $0 です。" if ja else "The settlement rail receives net transfers. Visibility of underlying obligations depends on clearing configuration; 100% balanced loops settle with $0 on-chain.",
    }
    return f'''<figure class="fig"><svg class="chart" viewBox="0 0 1050 226" role="img" aria-label="{escape(t['title'])}">
  <!-- Left box: Gross (muted monochrome) -->
  <rect x="0" y="10" width="430" height="176" rx="12" fill="var(--bg)" stroke="var(--line-2)" stroke-width="1.2"/>
  <text x="20" y="38" font-size="10.5" fill="var(--fg-3)" letter-spacing="1.1">{escape(t['before_k'])}</text>
  <rect x="24" y="60" width="102" height="36" rx="8" fill="var(--bg-2)" stroke="var(--line-2)"/>
  <text x="75" y="83" text-anchor="middle" font-size="13" font-weight="600" fill="var(--fg)" font-family="var(--sans)">{escape(t['a'])}</text>
  <rect x="304" y="60" width="102" height="36" rx="8" fill="var(--bg-2)" stroke="var(--line-2)"/>
  <text x="355" y="83" text-anchor="middle" font-size="13" font-weight="600" fill="var(--fg)" font-family="var(--sans)">{escape(t['b'])}</text>
  <rect x="164" y="122" width="102" height="36" rx="8" fill="var(--bg-2)" stroke="var(--line-2)"/>
  <text x="215" y="145" text-anchor="middle" font-size="13" font-weight="600" fill="var(--fg)" font-family="var(--sans)">{escape(t['c'])}</text>
  <path d="M130 78 H298 m-6 -5 l6 5 l-6 5" fill="none" stroke="var(--fg-3)" stroke-width="1.4"/>
  <text x="215" y="70" text-anchor="middle" font-size="11.5" font-weight="600" fill="var(--fg-2)">$10M</text>
  <path d="M332 98 L272 132 m9 1 l-9 -1 l4 -8" fill="none" stroke="var(--fg-3)" stroke-width="1.4"/>
  <text x="322" y="132" text-anchor="middle" font-size="11.5" font-weight="600" fill="var(--fg-2)">$10M</text>
  <path d="M160 132 L98 98 m4 8 l-4 -8 l9 -1" fill="none" stroke="var(--fg-3)" stroke-width="1.4"/>
  <text x="108" y="132" text-anchor="middle" font-size="11.5" font-weight="600" fill="var(--fg-2)">$8M</text>
  <text x="20" y="176" font-size="12" fill="var(--fg-2)" font-family="var(--sans)">{escape(t['before_tot'])}</text>

  <!-- Center pill -->
  <path d="M446 98 H598 m-7 -6 l7 6 l-7 6" fill="none" stroke="var(--accent)" stroke-width="1.8"/>
  <rect x="438" y="64" width="168" height="24" rx="12" fill="var(--bg)" stroke="var(--accent)"/>
  <text x="522" y="79.5" text-anchor="middle" font-size="10" font-weight="700" fill="var(--accent)" font-family="var(--sans)">{escape(t['mid_s'])}</text>
  <text x="522" y="122" text-anchor="middle" font-size="9.5" fill="var(--fg-3)" letter-spacing="0.6">{escape(t['mid_k'])}</text>

  <!-- Right box: Net (single accent emphasis) -->
  <rect x="614" y="10" width="436" height="176" rx="12" fill="var(--bg)" stroke="var(--accent)" stroke-width="1.4"/>
  <text x="634" y="38" font-size="10.5" fill="var(--accent)" letter-spacing="1.1">{escape(t['after_k'])}</text>
  <rect x="638" y="68" width="110" height="40" rx="8" fill="var(--bg-2)" stroke="var(--line-2)"/>
  <text x="693" y="93" text-anchor="middle" font-size="13.5" font-weight="700" fill="var(--fg)" font-family="var(--sans)">{escape(t['a'])}</text>
  <path d="M754 88 H906 m-7 -6 l7 6 l-7 6" fill="none" stroke="var(--accent)" stroke-width="2"/>
  <text x="830" y="78" text-anchor="middle" font-size="13" font-weight="700" fill="var(--accent)">$2M</text>
  <rect x="914" y="68" width="110" height="40" rx="8" fill="var(--bg-2)" stroke="var(--line-2)"/>
  <text x="969" y="93" text-anchor="middle" font-size="13.5" font-weight="700" fill="var(--fg)" font-family="var(--sans)">{escape(t['c'])}</text>
  <rect x="638" y="124" width="386" height="28" rx="6" fill="var(--bg-2)" stroke="var(--line)"/>
  <text x="831" y="142" text-anchor="middle" font-size="11.5" fill="var(--fg-2)" font-family="var(--sans)">{escape(t['b_zero'])} · {escape(t['a_to_c'])}</text>
  <text x="634" y="176" font-size="12" font-weight="600" fill="var(--accent)" font-family="var(--sans)">{escape(t['after_tot'])}</text>

  <text x="0" y="212" font-size="11.5" fill="var(--fg-3)" font-family="var(--sans)">{escape(t['cap'])}</text>
</svg></figure>'''


def fmi_spine(lang):
    ja = lang == "ja"
    layers = [
        ("1. 共通暗号基盤" if ja else "1. CRYPTO FOUNDATION", "zkfmi-crypto", "ハイブリッド署名・KEM・ハッシュ証明" if ja else "Hybrid Sig · KEM · Hash Proofs"),
        ("2. 適格性・指図・MPC" if ja else "2. ELIGIBILITY & zkPI", "DeKYX / zkPI", "選択開示 KYx・支払指図・MPC 連携" if ja else "Scoped KYx · Instructions · MPC"),
        ("3. 清算・リスク管理" if ja else "3. CLEARING & RISK", "DeCCP", "証拠金・相殺・保証枠・破綻処理" if ja else "Margin · Netting · Guarantees"),
        ("4. 決済・原簿照合" if ja else "4. SETTLEMENT", "DeFMI", "単一台帳 DvP・PvP・原簿照合" if ja else "DvP · PvP Libraries · Reconcile"),
    ]
    spine = "コミットメントと暗号証明で、各モジュールの対象取引情報を保護します" if ja else "Commitments and proofs protect selected transaction data across modules"
    parts = [f'<figure class="fig"><svg class="chart" viewBox="0 0 1050 205" role="img" aria-label="{escape(spine)}">']
    parts.append('<line x1="60" y1="30" x2="990" y2="30" stroke="var(--line-2)" stroke-width="1.5" stroke-dasharray="5 5"/>')
    parts.append(f'<text x="525" y="18" text-anchor="middle" font-size="11.5" fill="var(--fg-2)" font-family="var(--sans)">{escape(spine)}</text>')
    for i, (k, ttl, sub) in enumerate(layers):
        x = i * 268
        cx = x + 122
        node_c = "var(--accent)" if i == 3 else "var(--fg-3)"
        box_s = "var(--accent)" if i == 3 else "var(--line-2)"
        parts.append(f'<line x1="{cx}" y1="30" x2="{cx}" y2="62" stroke="var(--line-2)" stroke-width="1.2"/>')
        parts.append(f'<circle cx="{cx}" cy="30" r="4.5" fill="{node_c}"/>')
        parts.append(f'<rect x="{x}" y="62" width="244" height="126" rx="12" fill="var(--bg)" stroke="{box_s}" stroke-width="1.2"/>')
        parts.append(f'<text x="{x+18}" y="94" font-size="10" fill="{node_c}" letter-spacing="1.2">{escape(k)}</text>')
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
        "fmi_spine": fmi_spine(lang),
    }
