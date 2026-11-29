# TRANSCRIPTS — news-image-20261128

## Build log

- v1 (29 Nov 2026, Executor kimi-k2.7-code via DashScope): format baru
  "THE DAY IN ORBIT" (bukan v10 — perintah Firt: jangan gunakan format v10).
  49 cerita, 6 lead + 12 scene + 31 brief, 6 roundel, Day Arc 8 node,
  World Strip 18 dot, Region Digest, footer DATE CHECK.
  Build pertama (kimi-k2.7-code, 24.113 token): 200.953 byte, 1024x1024 RGB.
- v1-fix1: perbaiki Arc (judul vs node 04:13 bertumpuk), Source/Chip Lead
  meluber keluar kartu, headline Scene bertumpuk Source (kartu 82px tidak
  muat → 84px), dot World Strip bergerombol, brief Digest meluber antar
  kolom (tambah truncate). 191.894 byte.
- v1-fix2: Digest 4 kolom → 3 kolom (caps 10px ~6,8px/karakter: kolom 239px
  hanya muat ~34 karakter; kolom 322px muat semua brief utuh + sumber),
  realokasi tinggi seksi, hapus label benua World Strip yang tertutup dot,
  guard jarak city/tag Lead. 209.550 byte.
- v1-fix3 (FINAL): dot World Strip r=8, baris 18px (sebelumnya 14px <
  diameter 18px, dot 8/9 menumpuk vertikal), hapus label OCEANIA yang
  tertutup dot 17. 209.113 byte, SHA-256
  a0b4168f6b1f96781c6a4f86c61955805d183784e2c58e5a6df72f603fe72268.
  Cek visual penuh + thumbnail 300px: tidak ada teks terpotong/bertumpuk;
  semua 49 nomor, 6 roundel, 8 node arc, 18 dot terbaca.

## Asal daftar cerita (catatan jujur)

Teks verbatim 49 cerita Planner TIDAK sampai ke konteks Executor (hanya
ringkasan format "THE DAY IN ORBIT" Varian A + peringatan validasi yang
diteruskan Orchestrator). Daftar cerita di SPEC-ni28.md dibangun ulang
Executor dari sumber live dan diverifikasi independen via browser.search /
browser.open pada 29 Nov 2026 (Reuters, BBC, AFP, Guardian, AAP, ABC,
UPI, ESPN, PBS, CBC, FIFA, ANSA, Japan Times, SCMP, Al Jazeera,
France 24, Euronews, El Pais, Asharq, Yonhap, Africanews, CEC).
Format, anggaran tinggi, dan pil region mengikuti ringkasan cetak biru
Planner; isi cerita adalah hasil riset Executor sendiri.

## VERIFY-OR-DROP (penggantian setelah verifikasi independen)

- DROP Flydubai–Tel Aviv (pengumuman Kamis 26 Nov, bukan Sabtu) → brief
  no.33 diganti "SAUDI FILM '7 DOGS' OPENS IN CHINA" (SCMP, Sabtu).
- Sanaa 11 tewas adalah Jumat → brief no.34 diganti klaim Houthi
  "104 SAUDI RAIDS IN 24H" (Al Jazeera, Sabtu pagi, tag CLAIM).
- Brief no.44 Take That → "BRENTFORD THRASH MAN UTD 4-0" (Reuters, Sabtu).
- Lead no.3 Victoria: chip "EVENING AEDT", bukan jam UTC (hasil diproyeksi
  Sabtu malam AEDT; 21:00 UTC tidak terverifikasi).
- Kunar no.1: pakai BBC terbaru 10 tewas / 110 luka (AP awal 7/99 dicatat
  di DATE CHECK sebagai konflik angka).
- Klaim drone Rusia 1.246 (no.4) tetap tag CLAIM (tidak terverifikasi
  independen). Klaim Houthi 104 raid (no.34) juga klaim, bukan fakta.
- Roundel: semua label ≥11px (tidak ada pengecualian 9–10px).

## Caveat tanggal (juga di footer DATE CHECK)

- German budget (no.11): voting Jumat 27 Nov, dilaporkan Sabtu 28 Nov.
  Tanpa angka suara (laporan bertentangan 316 vs 317).
- Peru crash (no.18): kecelakaan Kamis malam 26 Nov, ditemukan Jumat,
  BBC melaporkan Sabtu 28 Nov.
- Gaza MSF (no.8): serangan Jumat malam, pernyataan MSF Sabtu 28 Nov.
- Canary boat (no.13): perahu ditemukan Jumat, toll 14 dikonfirmasi
  Sabtu 28 Nov (Reuters).
- Taiwan (no.5): hitungan preliminary sampai CEC mengonfirmasi 4 Des.
- LEFT OUT (hari lain): EU budget collapse, USAF cloud hack, UK migration
  77,000, Norse bankruptcy, Shanghai +3,7% (semua Jumat 27 Nov).

## Verifikasi

- 1024x1024, RGB, 209.113 byte (< 1.048.576).
- main.py 2x run → SHA-256 identik (lihat log verifikasi di folder kerja).
- 49 nomor unik 1–49 tepat sekali; dot world strip 1–18 cocok nomor
  lead/scene; pil region berjumlah 49 (10/2/17/3/9/1/5/2).
- Tanpa network di build script maupun main.py; deterministik.

## REVISI v2 — audit tanggal total (29 Nov 2026, perintah Firt: "Revisi dulu beritanya harus valid semua")

Standar ketat: peristiwa TERJADI Sabtu 28 Nov 2026, ATAU pertama kali
dilaporkan/diumumkan Sabtu dengan peristiwa intinya juga Sabtu. Cerita
Jumat/Kamis WAJIB keluar. Audit memeriksa SEMUA 49 cerita v1 via
browser.search (Reuters, BBC, AP, AFP, Guardian, dll). Hasil: 26 DROP,
23 KEEP (3 perbaikan angka), 26 slot diisi pengganti terverifikasi Sabtu.
Caveat tanggal untuk cerita yang DIPAKAI: NOL — footer DATE CHECK v2
hanya mencantumkan klaim tak terverifikasi + hitungan preliminary Taiwan
+ daftar cerita hari lain yang DITINGGALKAN.

### DROP v1 → pengganti v2 (alasan tanggal + sumber pengganti)
- no.6 Spain votes Sunday (vote Minggu 29 Nov; rally terakhir Jumat) →
  LEAD no.6 KAMCHATKA M6.7 (USGS, Sabtu 13:15 UTC, 62 km NNW Yelizovo,
  188 km, tanpa korban/kerusakan/tsunami).
- no.8 Gaza MSF (serangan Jumat malam; pernyataan MSF Sabtu) → SCENE no.8
  FALKLANDS: ITLOS tolak gugatan Argentina 18-3 (Reuters, Sabtu).
- no.10 Gulf of Oman ship (diserang Kamis 26 Nov, diumumkan Jumat) →
  SCENE no.10 LA QUAKE M5.0 (promosi brief 22; USGS, Sabtu 09:30 PT).
- no.11 German budget €556bn (voting Jumat 27 Nov, Reuters 317–260) →
  SCENE no.11 MACY'S PARADE (promosi brief 21; AP, Sabtu 08:30 ET).
- no.13 Canary boat (ditemukan Jumat; toll 14 dikonfirmasi Sabtu) →
  SCENE no.13 8 NATIONS URGE PA VOTE (Reuters, pernyataan Sabtu).
- no.14 Mackenzie cult 123 (vonis Jumat 27 Nov, Mombasa) → SCENE no.14
  CHIANG RE-ELECTED TAIPEI MAYOR (AFP/CNA, Sabtu, 781.312 suara 53,72%).
- no.15 DWP hack (terdeteksi Kamis malam 26 Nov) → SCENE no.15 MALININ
  WINS NHK TROPHY 305.31 (AFP, free skate + total Sabtu; rekor 114.81
  adalah JUMAT — tidak dipakai di mana pun sebagai cerita).
- no.17 Malinin 114.81 record (short program Jumat 27 Nov, Reuters) →
  SCENE no.17 BRENTFORD 4-0 MAN UTD (promosi brief 44; Reuters, Sabtu).
- no.18 Peru helicopter (jatuh Kamis malam 26 Nov) → SCENE no.18
  PALMEIRAS 4TH LIBERTADORES (promosi brief 30; Reuters, final Sabtu).
- no.19 Halk TV (penangkapan Jumat 27 Nov; raid Oktober) → brief no.29
  HOUTHIS CLAIM AIRPORT HIT, UNCONFIRMED (Al Jazeera, klaim Sabtu 19:40 GMT).
- no.20 S&P +1.6% Black Friday (Jumat 27 Nov) → brief no.30 SAUDI
  COALITION HITS HOUTHI SITES (Reuters, operasi Sabtu malam).
- no.23 US storms (nor'easter Kamis–Jumat; mati lampu puncak Kamis malam)
  → brief no.42 EAST COAST CLEANUP, 400,000 DARK (AP, Sabtu pagi).
- no.24 OpenAI countersues Apple (filed Jumat 27 Nov) → brief no.31 ONE
  NATION PROJECTED FIRST VIC SEAT (ABC, proyeksi Sabtu, Kalkallo).
- no.25 US women 8-0 (pertandingan Jumat malam 27 Nov, US Soccer) →
  brief no.45 CANADA 4-0 PANAMA (AP, Sabtu, + tiket LA28).
- no.27 Canada Bill 21 (putusan Jumat 27 Nov) → brief no.32 CARROLL
  LOSES OWN SEAT NIDDRIE (ABC, Sabtu).
- no.29 Crew knock Inter Miami (pertandingan Jumat malam 27 Nov, MLS) →
  brief no.46 MEXICO 4-2 HAITI (Reuters, Sabtu, Ovalle 2 gol).
- no.31 Kuwait drone (serangan Kamis 26 Nov; Tajani bicara Jumat) →
  brief no.33 COALITION PASSES 45 SEATS IN VIC (ABC, Sabtu).
- no.34 Houthi 104 raids (klaim Jumat malam, cakup 24 jam sebelumnya) →
  brief no.34 GREENS WIN 7 SEATS IN VICTORIA (ABC, Sabtu).
- no.37 Serbia students (diumumkan Jumat 27 Nov) → brief no.35 LABOR
  WORST RESULT, 5 SEATS (ABC, Sabtu).
- no.38 Estonia border (keputusan 20 Nov; dikonfirmasi Jumat) → brief
  no.36 ONE NATION 2ND ON PRIMARY, 21% (ABC, Sabtu).
- no.39 Frederiksen row (komentar 17 Nov; pengunduran dilaporkan Jumat
  27 Nov 19:02) → brief no.37 LEE WINS NEW TAIPEI MAYOR (CNA, Sabtu).
- no.40 S&P cuts France outlook (Jumat 27 Nov) → brief no.38 CHANG
  RE-ELECTED TAOYUAN MAYOR (CNA, Sabtu).
- no.45 Uganda mRNA Ebola trial (diluncurkan Jumat 27 Nov, Reuters) →
  brief no.39 DPP WINS TAICHUNG, TAINAN, KAOHSIUNG (CNA, Sabtu).
- no.46 Guinea-Bissau delays vote (dekrit Kamis 26 Nov; diumumkan Jumat)
  → brief no.40 TAIPEI TURNOUT 72.14% (CNA, Sabtu).
- no.47 Japan births (statistik H1 2026 dirilis 4 Nov 2026) → brief no.41
  MYANMAR RAKHINE STRIKE KILLS 9 (AFP, serangan kedua Sabtu).
- no.49 AFLW North Melbourne (grand final Jumat malam 27 Nov) → brief
  no.47 USC THRASH UCLA 45-10 (AP, Sabtu, Rose Bowl).
- Tambahan brief baru (slot dari promosi scene): no.43 CHINA PLA
  AMPHIBIOUS DRILL (Conflict Tracker, Dacheng Bay, Sabtu); no.44 LIAONING
  CARRIER BACK IN S. CHINA SEA (Xinhua, Sabtu); no.48 BAYERN 0-0
  HAMBURG, KIMMICH RED (Reuters, Sabtu); no.49 ATLETICO EDGE ELCHE 3-2
  (Flashscore, Sabtu).

### Perbaikan angka pada cerita KEEP (v2)
- no.7 Myanmar wedding: "~20 dead" → "21 dead" (AFP via rescue group:
  21 tewas incl 5 anak, 40+ luka).
- no.12 France march: "7 police hurt" DIHAPUS (tidak terverifikasi di
  Reuters; yang terverifikasi: 44.500 peserta, 12.500 di Paris, Sabtu).
- no.4 Russia 1,246: bodi "nine killed, seven in Nizhyn" → "at least 10
  killed across Ukraine" (Reuters/AP, Sabtu); tetap tag CLAIM.
- no.36 Tirana: "30 HURT" → "35 HURT" (Kemenkes, Sabtu).
- Roundel v2: 1,246 / 10 / 21 / M6.7 / 305.31 / 44,500 (Canary 14, cult
  123, €556bn, 114.81 keluar semua). Arc v2: MORNING Kunar, 13:15 UTC
  Kamchatka, 16:20 UTC Taiwan, 16:30 UTC Victoria, 17:00 UTC France,
  17:30 UTC LA quake, 19:40 UTC Houthi claim, 21:06 UTC Netanyahu
  (Halk TV 04:13, Macy's 19:54, DWP 21:22 keluar).
- Pil region v2 dihitung ulang: N AMERICA 8 • S AMERICA 2 • EUROPE 10 •
  AFRICA 0 • MIDDLE EAST 7 • S ASIA 1 • E ASIA 14 • OCEANIA 7 (= 49).

### Mesin revisi v2
- kimi-k2.7-code (mesin utama) GAGAL 2x: RemoteDisconnected dari endpoint
  DashScope setelah ~272 detik (panggilan ke-1 hilang karena restart
  runtime; panggilan ke-2 tercatat di kimi_v2_out.txt, 0 token terpakai).
  Cadangan qwen3.7-plus BERHASIL: prompt 3.436 + completion 14.782 =
  18.218 token (dari log CLI dashscope.py); sisa kuota belum terverifikasi
  live. Output qwen diperiksa + dikoreksi Executor: DATECHECK/SOURCES
  digabung jadi string tunggal (build memakai wrap() string), PIL_STR
  dikembalikan ke format v1 dengan "AFRICA 0", "115M" → "$115M".
- Catatan: v1 Executor kimi-k2.7-code 24.113 token (1 panggilan) tetap
  tercatat di atas; total revisi v2 = 18.218 token qwen3.7-plus.

### Verifikasi v2
- 1024x1024, RGB, 200.029 byte (< 1.048.576), SHA-256
  1b9256eae7110c098f8288fd572556a7dfa2d3ddf807c8bc0abebac15212d00f
  (main.py 2x run ke out1/out2, identik).
- 49 nomor unik 1–49; dot 1–18 cocok; pil region = 49 (8/2/10/0/7/1/14/7);
  jarak dot per baris min 33,1px (≥24px).
- Cek visual penuh + thumbnail ~300px: tidak ada teks terpotong/bertumpuk;
  roundel + tanggal terbaca dulu. Duel simulator TIDAK dijalankan di v2
  (hemat; tanggal adalah gate keras, bukan skor).
