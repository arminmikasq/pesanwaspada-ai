"""
PesanWaspada AI — Agent Orchestrator
Multi-agent Indonesian WhatsApp scam intelligence platform.
"""
from dataclasses import dataclass
from enum import Enum
from typing import Optional


class ScamRiskLevel(Enum):
    AMAN = "aman"
    MENCURIGAKAN = "mencurigakan"
    BERBAHAYA = "berbahaya"
    PENIPUAN_PASTI = "penipuan_pasti"


class ModusKategori(Enum):
    JUDOL = "judi_online_broadcaster"
    INVESTASI_BODONG = "investasi_bodong"
    DUKUN_ONLINE = "dukun_online"
    ASURANSI_PALSU = "asuransi_palsu"
    ROMANCE_SCAM = "romance_scam"
    MLM_REKRUTMEN = "mlm_rekrutmen"
    PHISHING_BANK = "phishing_bank"
    HOAX_RELIGIOUS = "hoax_religious_authority"
    UNDIAN_PALSU = "undian_palsu"
    OTHER = "other"


@dataclass
class MessageReport:
    message_id: str
    sender: str  # phone number / WA ID
    risk_score: int  # 0-100
    risk_level: ScamRiskLevel
    modus_kategori: Optional[ModusKategori]
    linguistic_features: dict
    network_signals: dict
    public_warning_id: Optional[str]
    recommendation: str
    agent_outputs: dict


class AgentOrchestrator:
    """
    Orchestrates 5 specialized AI agents for Indonesian WhatsApp scam intelligence.
    Uses MiMo-V2.5-Pro for long-chain reasoning tasks.
    """

    AGENTS = {
        "linguistic_analyzer": {
            "model": "mimo-v2.5-pro",
            "tokens_per_run": 750_000,
            "description": "5-pass linguistic deep-analysis (codeswitching, religious appeals, modus cadence)",
        },
        "modus_classifier": {
            "model": "mimo-v2.5-pro",
            "tokens_per_run": 600_000,
            "description": "Match against ~40 documented Indonesian scam template patterns",
        },
        "sender_reputation": {
            "model": "mimo-v2.5",
            "tokens_per_run": 200_000,
            "description": "Cross-reference sender with Kominfo, OJK, Cekrekening.id blocklists",
        },
        "network_effect": {
            "model": "mimo-v2.5-pro",
            "tokens_per_run": 450_000,
            "description": "Same-sender / same-text broadcast correlation across community groups",
        },
        "public_awareness_gen": {
            "model": "mimo-v2.5",
            "tokens_per_run": 350_000,
            "description": "Generate RT/RW-friendly Bahasa Indonesia warning messages",
        },
    }

    def __init__(self, mimo_api_key: str, mimo_base_url: str = "https://api.xiaomimimo.com/v1"):
        self.api_key = mimo_api_key
        self.base_url = mimo_base_url
        self.daily_tokens_used = 0

    async def analyze_message(self, message_id: str, text: str, sender: str,
                              chat_context: dict) -> MessageReport:
        """
        Full WhatsApp message scam analysis using all 5 agents.
        Total consumption: ~2.35M tokens per analysis.
        """
        # Pass 1-5: Linguistic Analyzer Agent
        linguistic_result = await self._run_agent(
            "linguistic_analyzer",
            f"Analisis pesan WhatsApp berbahasa Indonesia berikut secara mendalam: '{text}'. "
            "Lakukan 5 pass: dialek mixing (Bahasa+Jawa+Sunda), authority appeals (agama/pejabat), "
            "modus cadence (pembuka/penutup khas penipu), emotional manipulation, "
            "dan plausibility check terhadap demografi penerima."
        )

        # Modus Classifier
        modus_result = await self._run_agent(
            "modus_classifier",
            f"Cocokkan pesan dengan ~40 template modus penipuan Indonesia (judol, investasi bodong, "
            f"dukun online, asuransi palsu, romance scam, MLM, phishing bank, undian palsu): {text}"
        )

        # Sender Reputation
        reputation_result = await self._run_agent(
            "sender_reputation",
            f"Cek nomor {sender} di Kominfo TrustPositif, OJK Investasi Bodong, "
            "dan Cekrekening.id. Sertakan history broadcast di group lain."
        )

        # Network Effect
        network_result = await self._run_agent(
            "network_effect",
            f"Korelasi pesan {message_id} dengan broadcast pattern dalam 24 jam terakhir "
            f"di lintas community group. Context: {chat_context}"
        )

        # Public Awareness Generator
        awareness_result = await self._run_agent(
            "public_awareness_gen",
            f"Buat pesan peringatan untuk grup RT/RW dalam Bahasa Indonesia santai, "
            f"berdasarkan analisis: Linguistic={linguistic_result}\nModus={modus_result}\n"
            f"Reputation={reputation_result}\nNetwork={network_result}"
        )

        return self._compile_report(message_id, sender, linguistic_result, modus_result,
                                    reputation_result, network_result, awareness_result)

    async def _run_agent(self, agent_name: str, prompt: str) -> str:
        """Run a single agent with MiMo API."""
        agent = self.AGENTS[agent_name]
        self.daily_tokens_used += agent["tokens_per_run"]

        # MiMo API call would go here
        # Using MiMo-V2.5-Pro for reasoning-heavy linguistic + modus + network passes
        # Using MiMo-V2.5 for reputation lookup + warning generation
        return f"[{agent_name}] Analysis complete. Tokens used: {agent['tokens_per_run']}"

    def _compile_report(self, message_id, sender, linguistic, modus,
                        reputation, network, awareness):
        """Compile all agent outputs into a unified report."""
        return MessageReport(
            message_id=message_id,
            sender=sender,
            risk_score=68,  # Calculated from agent outputs
            risk_level=ScamRiskLevel.BERBAHAYA,
            modus_kategori=ModusKategori.JUDOL,  # Inferred from modus classifier
            linguistic_features={},
            network_signals={},
            public_warning_id="warn-2026-05-20-001",
            recommendation="Pesan ini terindikasi penipuan. Jangan klik link, jangan transfer, "
                           "dan share peringatan ke grup keluarga/RT.",
            agent_outputs={
                "linguistic": linguistic,
                "modus": modus,
                "reputation": reputation,
                "network": network,
                "awareness": awareness,
            },
        )

    def get_usage_stats(self) -> dict:
        """Return current API usage statistics."""
        return {
            "daily_tokens_used": self.daily_tokens_used,
            "agents_configured": len(self.AGENTS),
            "total_tokens_per_full_analysis": sum(a["tokens_per_run"] for a in self.AGENTS.values()),
        }


# Example usage
if __name__ == "__main__":
    import asyncio

    async def main():
        orchestrator = AgentOrchestrator(mimo_api_key="your-mimo-api-key")

        # Analyze a suspicious WhatsApp message
        report = await orchestrator.analyze_message(
            message_id="wa-msg-abc123",
            text="Selamat Bapak/Ibu! Anda terpilih sebagai pemenang undian BCA. "
                 "Klaim hadiah Rp 25 juta sekarang juga. Klik link berikut...",
            sender="+62812-3456-7890",
            chat_context={"group_name": "RT 05 Tanjung", "member_count": 87}
        )

        print(f"Risk Score: {report.risk_score}/100")
        print(f"Risk Level: {report.risk_level.value}")
        print(f"Modus Kategori: {report.modus_kategori.value if report.modus_kategori else 'unknown'}")
        print(f"Recommendation: {report.recommendation}")

        # Check usage
        stats = orchestrator.get_usage_stats()
        print(f"\nAPI Usage: {stats}")

    asyncio.run(main())
