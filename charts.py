"""Inline executive SVG diagrams for zkfmi.com (EN and JA). Zero external dependencies."""
from html import escape


def vault_netting_flow(lang):
    ja = lang == "ja"
    t = {
        "title": "非カストディ Vault 間 USDC/EURC 原子ネッティングの流れ" if ja else "Non-Custodial Vault-to-Vault USDC/EURC Atomic Netting",
        "s1_k": "STEP 01 · 秘匿相殺計算" if ja else "STEP 01 · CONFIDENTIAL SOLVE",
        "s1_t": "Umbraind MPC + DeCCP" if ja else "Umbraind MPC + DeCCP",
        "s1_l1": "確定済み債権・債務を秘密分散" if ja else "Encrypted bilateral payables submitted",
        "s1_l2": "取引グラフを開示せず純額計画を算出" if ja else "Multilateral net schedule computed",
        "s1_l3": "PQC 保存則証明を付与（鍵・資金不保持）" if ja else "PQC conservation proof attached (zero keys)",
        "s2_k": "STEP 02 · 既存 Vault 独立署名" if ja else "STEP 02 · VAULT-SIDE SIGNING",
        "s2_t": "Taurus / Sygnum / Fireblocks / Safe",
        "s2_l1": "各参加者が自社の規制 Vault で検証" if ja else "Each participant verifies in its own vault",
        "s2_l2": "EIP-3009 (事前 approve 不要) / EIP-712" if ja else "EIP-3009 (no prior approve) / EIP-712",
        "s2_l3": "Circle FiatTokenV2_2 ERC-1271 Safe 対応" if ja else "Circle FiatTokenV2_2 ERC-1271 Safe native",
        "s3_k": "STEP 03 · Zero-TVL 原子実行" if ja else "STEP 03 · ZERO-TVL ATOMIC EXEC",
        "s3_t": "StablecoinNettingRouter.sol",
        "s3_l1": "ETH / Avalanche / Base で 1 Tx 同時確定" if ja else "Single-tx atomic settlement (ETH/AVAX/Base)",
        "s3_l2": "管理者鍵ゼロ · Router 残高は常に 0.00" if ja else "Zero owner keys · Router balance always 0.00",
        "s3_l3": "マルチ RPC M-of-N + finalized 検証" if ja else "Multi-RPC M-of-N + finalized verification",
        "cap": "100% 相殺サイクルはオンチェーン送金 0 件のまま ZeroTransferOffsetSettlement（ハイブリッド耐量子署名＋保存則証明）で正式確定。" if ja else "100% offset cycles settle formally via ZeroTransferOffsetSettlement (hybrid-PQ quorum + conservation proof) with zero on-chain token movement.",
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
        ("01 · ELIGIBILITY", "DeKYX", "非連結・耐量子適格性検証" if ja else "Unlinkable PQC Eligibility", "var(--accent-3)"),
        ("02 · DISCOVERY", "QOMM / OCLOB", "秘匿 RFQ・秘匿連続指値板" if ja else "Oblivious RFQ & Order Book", "var(--accent-2)"),
        ("03 · CLEARING", "DeCCP + EVM Rail", "ネッティング・証拠金・USDC/EURC" if ja else "Netting, Margin & USDC/EURC Rail", "var(--accent-3)"),
        ("04 · SETTLEMENT", "zkPI + DeFMI", "DvP 1–3・証明付き原子確定" if ja else "DvP 1–3 & Proof-Gated Finality", "var(--accent)"),
    ]
    spine = "同一のコミットメントと耐量子証明が一貫して貫通（平文は全層で不保持）" if ja else "One unopened commitment & hybrid post-quantum proof spine across all four layers"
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
        "vault_netting_flow": vault_netting_flow(lang),
        "fmi_spine": fmi_spine(lang),
    }
