# Brief: Agent Skills dan portabilitasnya

## Intinya

Skill itu format folder, bukan fitur model. Sekarang sudah jadi standar terbuka (Agent Skills), jadi satu skill bisa dipakai lintas agent/model, dengan beberapa batasan di level harness.

## Apa itu

- Skill = folder berisi `SKILL.md` (frontmatter YAML + isi Markdown), opsional `scripts/`, `references/`, `assets/`.[1]
- Field wajib: `name` (maks 64 karakter, huruf kecil/angka/hyphen) dan `description` (maks 1024 karakter, jelasin fungsi + kapan dipakai). Opsional: `license`, `compatibility`, `metadata`, `allowed-tools` (eksperimental).[1]
- Anthropic bikin formatnya (Oktober 2025), lalu merilisnya sebagai standar terbuka di agentskills.io pada 18 Desember 2025.[2] Menurut satu sumber sekunder, standar ini kemudian diserahkan ke Agentic AI Foundation (Linux Foundation) dan diadopsi 70+ platform.[6] Klaim ini belum gue verifikasi ke sumber primer.

## Cara kerja: progressive disclosure

1. Saat start, agent cuma memuat `name` + `description` semua skill ke system prompt.[2]
2. Kalau task cocok, agent baca `SKILL.md` penuh.[2]
3. File tambahan dibaca hanya kalau dibutuhkan.[2]

Spec menyarankan `SKILL.md` di bawah 500 baris dan sekitar 5.000 token.[5] Satu sumber memperkirakan ~100 token per skill untuk tahap 1.[3]

## Terikat ke model/agent?

- Model: tidak. Yang bikin skill jalan itu loader di harness, bukan model. Spec sengaja tidak mengatur lokasi penyimpanan maupun cara agent memuatnya.[7]
- Agent: format file seragam, tapi detail operasional beda-beda.

Agent yang membaca format ini (per dokumentasi vendor, dicek sumber sekunder Okt-Des 2026): Claude Code, Codex, Cursor, Gemini CLI, GitHub Copilot/VS Code, OpenCode.[4] Chat app (ChatGPT, Gemini app) juga mendukung lewat upload dengan syarat paket tertentu.[6]

## Bagian yang TIDAK portable

- Lokasi folder. `.agents/skills/` dibaca Codex, Gemini CLI, Copilot, Cursor, OpenCode.[3] Claude Code hanya mendokumentasikan `.claude/skills/`, dan Codex/Gemini CLI tidak membaca `.claude/skills/`.[5] Jadi tidak ada satu folder yang dibaca semua agent; solusinya taruh di dua tempat atau symlink.[6]
- Sintaks pemanggilan manual: `/`, `@`, `$` beda per produk. Spec tidak mengaturnya.[3]
- Field frontmatter ekstra (`paths`, `disable-model-invocation`, `user-invocable`, `context: fork`) bersifat vendor-specific.[4] `allowed-tools` dukungannya bervariasi.[7]
- Batas lingkungan: Claude API tanpa akses jaringan/install paket; Codex membatasi daftar skill ke ~2% context window.[5]
- Gemini CLI minta persetujuan user sebelum skill dimuat.[5]

## Resep skill generic

1. Frontmatter hanya field spec: `name` (harus sama dengan nama folder), `description`.[1][7]
2. Description diawali pola "Use when ...", trigger word di depan. Ini satu-satunya yang dilihat agent sebelum memutuskan load.[3]
3. Jangan hard-code sigil atau nama tool (tulis "pakai skill pdf", bukan "jalankan /pdf").[3]
4. Isi singkat; detail pindah ke `references/` satu level dalam, dengan petunjuk kapan dibaca.[7]
5. Script portable (bash/python stdlib), dan tulis kebutuhan environment di `compatibility`.[1]
6. Simpan di `.agents/skills/<name>/`, plus salinan/symlink ke `.claude/skills/` kalau Claude Code ikut dipakai.[5][6]
7. Validasi dengan `skills-ref validate` dari repo agentskills, lalu tes di tiap agent target karena perilaku trigger dan tool beda-beda.[6]

## Caveat riset

- Dokumen spec dan Anthropic adalah sumber primer. Tabel dukungan per-agent berasal dari blog pihak ketiga yang mengutip dokumentasi vendor; area ini berubah tiap bulan, jadi cek docs vendor sebelum bergantung.
- Gue baca snippet hasil pencarian, bukan semua halaman penuh.

## Sources

[1] https://agentskills.io/specification
[2] https://anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills
[3] https://www.legendu.net/articles/2026/12/how-ai-coding-agent-clis-discover-and-invoke-skill/
[4] https://claudeskills.page/guides/agent-skills-in-other-tools
[5] https://9io.ai/blog/agent-skills-guide
[6] https://www.prompthackers.co/blog/agent-skills
[7] https://developers.cloudflare.com/agents/concepts/agent-skills
