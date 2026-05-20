# 📱 PesanWaspada AI

Multi-Agent Indonesian WhatsApp Scam Intelligence Platform powered by MiMo AI.

## Architecture

```
┌─────────────────────────────────────────────────┐
│              PesanWaspada AI                     │
├─────────────────────────────────────────────────┤
│  ┌──────────┐ ┌──────────┐ ┌──────────────────┐ │
│  │Linguistic│ │  Modus   │ │ Sender           │ │
│  │ Analyzer │ │Classifier│ │ Reputation       │ │
│  │ Agent    │ │ Agent    │ │ Agent            │ │
│  └────┬─────┘ └────┬─────┘ └───────┬──────────┘ │
│       │             │               │            │
│  ┌────┴─────────────┴───────────────┴──────────┐ │
│  │          Agent Orchestrator                  │ │
│  │          (Hermes Agent)                      │ │
│  └─────────────────┬───────────────────────────┘ │
│                    │                              │
│  ┌─────────────────┴───────────────────────────┐ │
│  │         MiMo-V2.5-Pro API                   │ │
│  │         (Long-chain Reasoning)              │ │
│  └─────────────────────────────────────────────┘ │
│                                                  │
│  ┌──────────┐ ┌──────────┐ ┌──────────────────┐ │
│  │ Network  │ │ Public   │ │ Indo Threat      │ │
│  │ Effect   │ │Awareness │ │ Data Layer       │ │
│  │ Agent    │ │Generator │ │ (Kominfo, OJK)   │ │
│  └──────────┘ └──────────┘ └──────────────────┘ │
└─────────────────────────────────────────────────┘
```

## Token Consumption Model

| Agent | Tokens/Operation | Frequency | Daily/User |
|-------|-----------------|-----------|------------|
| Linguistic Analyzer | 750K | 30/day | 22.5M |
| Modus Classifier | 600K | 30/day | 18M |
| Sender Reputation | 200K | 30/day | 6M |
| Network Effect | 450K | Continuous (24x/day) | 10.8M |
| Public Awareness Gen | 350K | 8/day | 2.8M |
| **Total** | | | **~60.1M/day** |

At 100 users (RT/RW moderators across Indonesian villages): ~6B tokens/day → ~180B/month

## Why Indonesia, Why MiMo

Indonesia has 130M+ active WhatsApp users and the highest concentration of Bahasa-localized scam variants in Southeast Asia: judi online (judol) broadcasters, asuransi palsu agents, dukun online, investasi bodong recruiters, romance scams targeting domestic workers, and MLM cell-group invitations. None of these are reliably caught by English-trained classifiers — the manipulation lives in dialect mixing (Bahasa + Javanese honorifics + emoticon clusters), Quranic reference misuse, and modus-specific cadence (e.g. "Selamat Bapak/Ibu, Anda terpilih...").

MiMo-V2.5-Pro's long-chain reasoning is essential because correctly classifying a scam isn't single-shot pattern matching — it requires:
1. Linguistic micro-features (codeswitching, religious-authority appeals)
2. Modus pattern matching against ~40 documented Indonesian scam templates
3. Cross-message correlation (the same number broadcasting to multiple chat groups within a 12-hour window)
4. Cultural plausibility check (would this message actually feel suspicious to its recipient demographic?)

Each pass is reasoning-heavy and benefits from MiMo's chain-of-thought architecture.

## Tech Stack

- **AI Models:** MiMo-V2.5-Pro (reasoning), MiMo-V2.5 (analysis)
- **Agent Framework:** Hermes Agent
- **IDE:** Cursor + Claude Code
- **Messaging:** WhatsApp Business Cloud API (Meta)
- **Threat Intel:** Kominfo TrustPositif, OJK Investasi Bodong, Cekrekening.id
- **Database:** PostgreSQL + Redis
- **Deploy:** Docker + Kubernetes

## Status

🚧 Development in progress — seeking MiMo API credits for production scale.

## License

MIT
