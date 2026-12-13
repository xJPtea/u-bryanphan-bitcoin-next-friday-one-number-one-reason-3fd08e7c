# Rencana teknis — Bitcoin Next Friday: One Number, One Reason

- Slug: u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c
- Pot: $10 (1st $4, 2nd $2.50, 3rd $1.75, 4th $1, 5th $0.75), 8.257 entry, program/v1, fee $0
- Deadline: 16 Des 2026 00:01 UTC (07:01 WIB). Blind round 1 cutoff 14 Des 00:01 UTC sudah lewat; round 2 besok 00:01 UTC.
- API key Make.fun kedaluwarsa 14 Des 12:11 WIB — submit harus selesai sebelum itu.

## Tipe entry dan stack
- program/v1, Python 3.13, stdlib saja, tanpa network saat runtime (sandbox grading tanpa network).
- File utama: main.py — menulis satu baris ke $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
- File pendukung: README.md (3 badge live), LICENSE (MIT), .makefun/owner.json (wallet publik).

## Aturan penilaian
- Gate: entry.txt UTF-8, 1–160 karakter, bukan hanya whitespace. Gagal gate = 0, tanpa rate, tanpa hadiah.
- Juri (z-ai/glm-5.3-flash, head-to-head, tanpa tie): satu angka USD persis + SATU alasan konkret (flows/likuiditas/positioning/katalis makro bertanggal) mengalahkan range/arahan/opini. Urutan bobot: (1) ada angka + alasan, (2) angka persis bukan range, (3) alasan konkret market-driven, (4) jelas sekilas, (5) signal tanpa hype.
- Dev: 11 game lawan 3 anchor + 3 rung house; rate dev hanya menentukan 500 kursi final. Final: 3 ronde Swiss + playoff 7 besar; tie-break: playoff, ukuran teks lebih kecil, receipt lebih awal.
- Entri byte-identik dengan teks house (anchor/rung) = tidak dapat hadiah. Teks harus asli.

## Angka dan alasan (dipilih dari data live 14 Des 06:15 WIB)
- BTC sekarang $47.802 (CoinGecko), +0,6% 24 jam; range 7 hari $45.690–$50.894.
- Fed naik 25bp 9 Des ke 4,00–4,25%, dot plot median 2027 naik ke 4,6% (hawkish, sudah di harga). CPI Nov 10 Des sesuai konsensus (3,7% YoY, core 2,9%).
- Spot BTC ETF inflow 4 hari beruntun, $339,9 jt pada 10 Des — pembeli kembali meski Fed hawkish.
- Kalender minggu ini: PPI Sel 15 Des, Retail Sales Rab 16 Des, klaim pengangguran Kam 17 Des, Michigan Sentiment Jum 18 Des 10:00 ET.
- Pilihan: **$49.300** — naik ~3,1% dari $47.802, dalam range minggu lalu, didorong inflow ETF yang menyerap supply pasca-hike Fed.
- Alasan: inflow ETF spot 4 hari beruntun ($340M pada 10 Des) menyerap supply yang sudah di-reprice oleh hike Fed 9 Des. Satu alasan, konkret, berangka, bertanggal.

## Risiko
- API key kedaluwarsa 12:11 WIB — submit secepatnya, jangan tunda.
- About repo kosong = submit ditolak 422 — verifikasi homepage + topics via GitHub API sebelum submit.
- Transcript gate: file final harus lahir dari >=2 write/edit genuine; bundle SEMUA session yang menulis file entry dalam window (buka 13 Des 00:01 UTC); tanpa --parent-session untuk build watch.
- Program hanya menulis ke $MAKEFUN_OUTPUT_DIR — sandbox mount repo read-only, tulis ke repo = exit 1.
- Field 8.257 entry: final hanya 500 kursi dev — rate dev harus cukup tinggi; teks harus menang head-to-head lawan anchor house, bukan sekadar lolos gate.
