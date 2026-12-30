"""
build_reference_tables.py — writes the reference (non-ridership) tables of the v4 master dataset:

  data/reference/ref_holidays_official.csv   national holidays + cuti bersama 2023–2026 (SKB 3 Menteri)
  data/reference/ref_events.csv              fare promotions, policy and network changes, disruptions
  data/reference/ref_school_holidays.csv     DKI school holiday periods (partial; status per row)
  data/reference/ref_ramadan.csv             Ramadan periods (status per row)
  out/dim_calendar.csv                       date-grain calendar 2023-01-01 .. 2026-12-31
  out/dim_fare_policy.csv                    fare products with validity periods
  out/ref_mrt_od_fare_matrix.csv             MRT station-pair fares (78 pairs)
  out/scenario_parameters.csv                scenario grid (NOT observations)

Every row carries source_id and status. Status vocabulary:
  VERIFIED          read on an official or primary page during the v4 audit
  SECONDARY         read in a reputable news article (full text)
  HEADLINE_ONLY     only a search-result headline seen; must be confirmed before use as a hard flag
  UNVERIFIED        from general knowledge; must be confirmed
"""
from pathlib import Path
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
REF = ROOT / "data/reference"; REF.mkdir(parents=True, exist_ok=True)
OUT = ROOT / "out"; OUT.mkdir(parents=True, exist_ok=True)

# ----------------------------------------------------------------------------
# 1. Official holidays (national = libur nasional; cuti = cuti bersama)
# ----------------------------------------------------------------------------
HOL = {
    # 2023: original SKB (bisnis.com 16-12-2022) + amendment (setkab: Idulfitri cuti 19,20,21,24,25 Apr; Iduladha cuti 28,30 Jun)
    "S2023": [("2023-01-01", "national", "Tahun Baru Masehi"), ("2023-01-22", "national", "Imlek"),
              ("2023-01-23", "cuti", "Imlek"), ("2023-02-18", "national", "Isra Mikraj"),
              ("2023-03-22", "national", "Nyepi"), ("2023-03-23", "cuti", "Nyepi"),
              ("2023-04-07", "national", "Wafat Isa Almasih"),
              ("2023-04-19", "cuti", "Idulfitri"), ("2023-04-20", "cuti", "Idulfitri"), ("2023-04-21", "cuti", "Idulfitri"),
              ("2023-04-22", "national", "Idulfitri"), ("2023-04-23", "national", "Idulfitri"),
              ("2023-04-24", "cuti", "Idulfitri"), ("2023-04-25", "cuti", "Idulfitri"),
              ("2023-05-01", "national", "Hari Buruh"), ("2023-05-18", "national", "Kenaikan Isa Almasih"),
              ("2023-06-01", "national", "Hari Lahir Pancasila"), ("2023-06-02", "cuti", "Waisak"),
              ("2023-06-04", "national", "Waisak"), ("2023-06-28", "cuti", "Iduladha"),
              ("2023-06-29", "national", "Iduladha"), ("2023-06-30", "cuti", "Iduladha"),
              ("2023-07-19", "national", "Tahun Baru Islam"), ("2023-08-17", "national", "Kemerdekaan RI"),
              ("2023-09-28", "national", "Maulid Nabi"), ("2023-12-25", "national", "Natal"),
              ("2023-12-26", "cuti", "Natal")],
    "S2024": [("2024-01-01", "national", "Tahun Baru Masehi"), ("2024-02-08", "national", "Isra Mikraj"),
              ("2024-02-09", "cuti", "Imlek"), ("2024-02-10", "national", "Imlek"),
              ("2024-03-11", "national", "Nyepi"), ("2024-03-12", "cuti", "Nyepi"),
              ("2024-03-29", "national", "Wafat Isa Almasih"), ("2024-03-31", "national", "Paskah"),
              ("2024-04-08", "cuti", "Idulfitri"), ("2024-04-09", "cuti", "Idulfitri"),
              ("2024-04-10", "national", "Idulfitri"), ("2024-04-11", "national", "Idulfitri"),
              ("2024-04-12", "cuti", "Idulfitri"), ("2024-04-15", "cuti", "Idulfitri"),
              ("2024-05-01", "national", "Hari Buruh"), ("2024-05-09", "national", "Kenaikan Isa Almasih"),
              ("2024-05-10", "cuti", "Kenaikan Isa Almasih"), ("2024-05-23", "national", "Waisak"),
              ("2024-05-24", "cuti", "Waisak"), ("2024-06-01", "national", "Hari Lahir Pancasila"),
              ("2024-06-17", "national", "Iduladha"), ("2024-06-18", "cuti", "Iduladha"),
              ("2024-07-07", "national", "Tahun Baru Islam"), ("2024-08-17", "national", "Kemerdekaan RI"),
              ("2024-09-16", "national", "Maulid Nabi"), ("2024-12-25", "national", "Natal"),
              ("2024-12-26", "cuti", "Natal")],
    # Added by Keppres after the SKB: voting days declared national holidays
    "K2024": [("2024-02-14", "national", "Pemungutan suara Pemilu 2024"),
              ("2024-11-27", "national", "Pemungutan suara Pilkada serentak 2024")],
    "S2025": [("2025-01-01", "national", "Tahun Baru Masehi"), ("2025-01-27", "national", "Isra Mikraj"),
              ("2025-01-28", "cuti", "Imlek"), ("2025-01-29", "national", "Imlek"),
              ("2025-03-28", "cuti", "Nyepi"), ("2025-03-29", "national", "Nyepi"),
              ("2025-03-31", "national", "Idulfitri"), ("2025-04-01", "national", "Idulfitri"),
              ("2025-04-02", "cuti", "Idulfitri"), ("2025-04-03", "cuti", "Idulfitri"),
              ("2025-04-04", "cuti", "Idulfitri"), ("2025-04-07", "cuti", "Idulfitri"),
              ("2025-04-18", "national", "Wafat Isa Almasih"), ("2025-04-20", "national", "Paskah"),
              ("2025-05-01", "national", "Hari Buruh"), ("2025-05-12", "national", "Waisak"),
              ("2025-05-13", "cuti", "Waisak"), ("2025-05-29", "national", "Kenaikan Isa Almasih"),
              ("2025-05-30", "cuti", "Kenaikan Isa Almasih"), ("2025-06-01", "national", "Hari Lahir Pancasila"),
              ("2025-06-06", "national", "Iduladha"), ("2025-06-09", "cuti", "Iduladha"),
              ("2025-06-27", "national", "Tahun Baru Islam"), ("2025-08-17", "national", "Kemerdekaan RI"),
              ("2025-09-05", "national", "Maulid Nabi"), ("2025-12-25", "national", "Natal"),
              ("2025-12-26", "cuti", "Natal")],
    "S2026": [("2026-01-01", "national", "Tahun Baru Masehi"), ("2026-01-16", "national", "Isra Mikraj"),
              ("2026-02-16", "cuti", "Imlek"), ("2026-02-17", "national", "Imlek"),
              ("2026-03-18", "cuti", "Nyepi"), ("2026-03-19", "national", "Nyepi"),
              ("2026-03-20", "cuti", "Idulfitri"), ("2026-03-21", "national", "Idulfitri"),
              ("2026-03-22", "national", "Idulfitri"), ("2026-03-23", "cuti", "Idulfitri"),
              ("2026-03-24", "cuti", "Idulfitri"), ("2026-04-03", "national", "Wafat Yesus Kristus"),
              ("2026-04-05", "national", "Paskah"), ("2026-05-01", "national", "Hari Buruh"),
              ("2026-05-14", "national", "Kenaikan Yesus Kristus"), ("2026-05-15", "cuti", "Kenaikan Yesus Kristus"),
              ("2026-05-27", "national", "Iduladha"), ("2026-05-28", "cuti", "Iduladha"),
              ("2026-05-31", "national", "Waisak"), ("2026-06-01", "national", "Hari Lahir Pancasila"),
              ("2026-06-16", "national", "Tahun Baru Islam"), ("2026-08-17", "national", "Kemerdekaan RI"),
              ("2026-08-25", "national", "Maulid Nabi"), ("2026-12-24", "cuti", "Natal"),
              ("2026-12-25", "national", "Natal")],
}
HOL_SOURCES = {
    "S2023": ("SKB 3 Menteri 2023 as amended (KB Menag 624/2023 et al.)",
              "https://kabar24.bisnis.com/read/20221216/15/1609336/libur-24-kali-ini-daftar-tanggal-merah-dan-cuti-bersama-tahun-2023 ; "
              "https://setkab.go.id/pemerintah-terbitkan-skb-perubahan-libur-nasional-dan-cuti-bersama-2023-2/", "VERIFIED"),
    "S2024": ("SKB 3 Menteri 2024", "https://setkab.go.id/inilah-skb-3-menteri-libur-nasional-dan-cuti-bersama-2024/", "VERIFIED"),
    "K2024": ("Keppres 10/2024 (14 Feb 2024) and Keppres 33/2024 (27 Nov 2024)",
              "https://jdih.setkab.go.id/PUUdoc/177137/Salinan_Keppres_Nomor_10_Tahun_2024.pdf ; "
              "https://peraturan.bpk.go.id/Details/308159/keppres-no-33-tahun-2024", "VERIFIED"),
    "S2025": ("SKB 3 Menteri 2025", "https://www.antaranews.com/berita/4505317/daftar-libur-nasional-dan-cuti-bersama-tahun-2025", "SECONDARY"),
    "S2026": ("SKB 3 Menteri 2026", "https://setneg.go.id/baca/index/inilah_skb_3_menteri_libur_nasional_dan_cuti_bersama_2026", "VERIFIED"),
}

hol_rows = []
for sid, items in HOL.items():
    name, url, status = HOL_SOURCES[sid]
    for d, kind, label in items:
        hol_rows.append({"date": d, "holiday_kind": kind, "holiday_name": label,
                         "source_id": sid, "source_title": name, "source_url": url, "status": status})
holidays = pd.DataFrame(hol_rows)
holidays.to_csv(REF / "ref_holidays_official.csv", index=False)

# Note for 2023: the 2023-04-19..25 Idulfitri cuti dates come from the setkab amendment page;
# the original Dec-2022 SKB listed 21, 24, 25, 26 April. The amended set is used.

# ----------------------------------------------------------------------------
# 2. Ramadan (government start dates). UNVERIFIED in this audit -> confirm with Kemenag isbat.
# ----------------------------------------------------------------------------
ramadan = pd.DataFrame([
    {"start": "2023-03-23", "end": "2023-04-21", "hijri": "1444", "status": "UNVERIFIED"},
    {"start": "2024-03-12", "end": "2024-04-09", "hijri": "1445", "status": "UNVERIFIED"},
    {"start": "2025-03-01", "end": "2025-03-30", "hijri": "1446", "status": "UNVERIFIED"},
    {"start": "2026-02-18", "end": "2026-03-19", "hijri": "1447", "status": "UNVERIFIED"},
])
ramadan["source_url"] = "Kemenag sidang isbat (to confirm)"
ramadan.to_csv(REF / "ref_ramadan.csv", index=False)

# ----------------------------------------------------------------------------
# 3. School holidays DKI (partial). Official basis: Keputusan Kadisdik DKI per school year.
# ----------------------------------------------------------------------------
school = pd.DataFrame([
    {"start": "2023-07-01", "end": "2023-07-09", "label": "libur kenaikan kelas 2022/23",
     "status": "SECONDARY", "note": "Kontan citing Kadisdik e-0047/2023; school year 2023/24 starts 2023-07-10",
     "source_url": "https://momsmoney.kontan.co.id/news/inilah-kalender-pendidikan-di-jakarta-tahun-20232024-jenjang-sd-smp-dan-smasmk"},
    {"start": "2023-12-16", "end": "2024-01-01", "label": "libur semester ganjil 2023/24",
     "status": "SECONDARY_CONFLICT", "note": "same article also states 18–30 Dec 2023; confirm with SK",
     "source_url": "https://momsmoney.kontan.co.id/news/inilah-kalender-pendidikan-di-jakarta-tahun-20232024-jenjang-sd-smp-dan-smasmk"},
    {"start": "2024-06-22", "end": "2024-07-07", "label": "libur kenaikan kelas 2023/24",
     "status": "SECONDARY_CONFLICT", "note": "same article also states 24 Jun–6 Jul 2024; confirm with SK",
     "source_url": "https://momsmoney.kontan.co.id/news/inilah-kalender-pendidikan-di-jakarta-tahun-20232024-jenjang-sd-smp-dan-smasmk"},
    {"start": None, "end": None, "label": "Jan–Jun 2023 (2022/23 calendar) and 2024/25, 2025/26 calendars",
     "status": "TODO", "note": "obtain Keputusan Kadisdik DKI for each school year", "source_url": ""},
])
school.to_csv(REF / "ref_school_holidays.csv", index=False)

# ----------------------------------------------------------------------------
# 4. Events: fare promotions, policy, network, disruptions
# ----------------------------------------------------------------------------
events = pd.DataFrame([
    # fare promotions (near-zero fares) — strong ridership shocks; must be flagged in features
    {"start": "2023-06-22", "end": "2023-06-22", "event_type": "fare_promo", "modes": "transjakarta|mrt_jakarta|lrt_jakarta",
     "detail": "Tarif Rp1, HUT DKI ke-496", "status": "HEADLINE_ONLY",
     "source_url": "https://ekonomi.bisnis.com/read/20230622/98/1667898/hut-dki-jakarta-tarif-mrt-lrt-dan-transjakarta-rp1-hari-ini"},
    {"start": "2024-06-22", "end": "2024-06-23", "event_type": "fare_promo", "modes": "transjakarta|mrt_jakarta|lrt_jakarta",
     "detail": "Tarif Rp1, HUT DKI ke-497 (one source says TJ 23–24 Jun: conflict)", "status": "HEADLINE_ONLY",
     "source_url": "https://www.metrotvnews.com/read/b7WCY8gX-asyik-naik-transjakarta-mrt-dan-lrt-jakarta-22-23-juni-cuma-rp1"},
    {"start": "2024-12-31", "end": "2025-01-01", "event_type": "fare_promo", "modes": "transjakarta|mrt_jakarta|lrt_jakarta",
     "detail": "Tarif Rp1 malam tahun baru (exact hours to confirm)", "status": "HEADLINE_ONLY",
     "source_url": "https://www.cnnindonesia.com/ekonomi/20241231100547-92-1182517/tarif-mrt-lrt-hingga-transjakarta-hanya-rp1-saat-tahun-baru"},
    {"start": None, "end": None, "event_type": "fare_promo", "modes": "transjakarta|mrt_jakarta|lrt_jakarta",
     "detail": "Gratis 2 hari, April 2025 (dates to confirm)", "status": "HEADLINE_ONLY",
     "source_url": "https://ekonomi.bisnis.com/read/20250421/98/1870514/transjakarta-lrt-dan-mrt-jakarta-gratis-2-hari-cek-tanggalnya"},
    {"start": "2025-06-22", "end": "2025-06-22", "event_type": "fare_promo", "modes": "transjakarta|mrt_jakarta|lrt_jakarta",
     "detail": "Tarif Rp1, HUT DKI ke-498", "status": "HEADLINE_ONLY",
     "source_url": "https://www.cnnindonesia.com/ekonomi/20250619073419-92-1241322/tarif-mrt-lrt-tj-hanya-rp1-pada-22-juni"},
    {"start": "2025-08-31", "end": "2025-09-07", "event_type": "fare_promo", "modes": "transjakarta|mrt_jakarta",
     "detail": "Tarif Rp1 (coincides with late-Aug 2025 unrest/disruption)", "status": "HEADLINE_ONLY",
     "source_url": "https://www.kompas.tv/info-publik/614702/tarif-layanan-transjakarta-dan-mrt-jakarta-rp1-berlaku-31-agustus-7-september-2025"},
    {"start": None, "end": None, "event_type": "fare_promo", "modes": "mrt_jakarta",
     "detail": "Tarif Rp1 Hari Perhubungan Nasional 2025, two days incl. 19 Sep (dates to confirm)", "status": "HEADLINE_ONLY",
     "source_url": "https://finance.detik.com/berita-ekonomi-bisnis/d-8115908/pengumuman-tarif-mrt-jakarta-cuma-rp-1-hari-ini-19-september"},
    {"start": "2025-10-05", "end": "2025-10-05", "event_type": "fare_promo", "modes": "transjakarta|mrt_jakarta|lrt_jakarta",
     "detail": "Tarif Rp80, HUT TNI (conditions apply)", "status": "HEADLINE_ONLY",
     "source_url": "https://ekonomi.bisnis.com/read/20251004/98/1917361/hut-tni-5-oktober-tarif-transjakarta-mrt-dan-lrt-hanya-rp80-ini-syaratnya"},
    {"start": "2026-04-24", "end": "2026-04-24", "event_type": "fare_promo", "modes": "transjakarta",
     "detail": "Tarif Rp1 Hari Angkutan Nasional", "status": "HEADLINE_ONLY",
     "source_url": "https://news.republika.co.id/berita/tdyysg484/hari-ini-tarif-bus-transjakarta-hanya-rp-1-per-penumpang"},
    {"start": "2026-06-22", "end": "2026-06-22", "event_type": "fare_promo", "modes": "mrt_jakarta",
     "detail": "Tarif Rp1 HUT DKI ke-499; MRT reported ~567k riders", "status": "HEADLINE_ONLY",
     "source_url": "https://megapolitan.antaranews.com/berita/537993/mrt-catat-567-ribu-penumpang-saat-tarif-rp1-hut-ke-499-jakarta"},
    # policy
    {"start": "2025-05-07", "end": None, "event_type": "policy_free_fare", "modes": "transjakarta|mrt_jakarta|lrt_jakarta",
     "detail": "Pergub 33/2025: free fare for 15 categories (retroactive from 7 May 2025)", "status": "VERIFIED",
     "source_url": "https://jdih.jakarta.go.id/dokumenPeraturanDirectory/0031/2025PERGUB003133.pdf"},
    {"start": "2027-01-01", "end": None, "event_type": "policy_fare_change", "modes": "transjakarta",
     "detail": "Announced TJ fare change; amount not published (outside data window)", "status": "SECONDARY",
     "source_url": "https://www.metrotvnews.com/read/kWDCmYyM-tarif-transjakarta-naik-januari-2027-mrt-lrt-menyusul"},
    # network
    {"start": "2026-09-17", "end": None, "event_type": "network_change", "modes": "lrt_jakarta",
     "detail": "LRT Jakarta Phase 1B Velodrome–Manggarai open to public (inauguration ~26 Aug 2026)", "status": "HEADLINE_ONLY",
     "source_url": "https://www.gebrak.id/2026/09/lrt-velodrome-manggarai-mulai-bisa-dinaiki-masyarakat-umum-17-september-catat-jadwalnya.html"},
    {"start": None, "end": None, "event_type": "network_change", "modes": "mrt_jakarta",
     "detail": "MRT Phase 2A Bundaran HI–Monas targeted end-2027 (no change inside 2023–2026 window)", "status": "SECONDARY",
     "source_url": "https://ekonomi.bisnis.com/read/20260417/98/1967421/mrt-bundaran-hi-monas-dibidik-beroperasi-akhir-2027-begini-progresnya"},
    # supporting case only (not a model alternative)
    {"start": "2023-12-01", "end": None, "event_type": "supporting_case_fare_change", "modes": "lrt_jabodebek",
     "detail": "Peak/off-peak caps start (KP-DJKA 266/2023); trainsets 12->16 same day (confounded)", "status": "SECONDARY",
     "source_url": "https://djka.kemenhub.go.id/sambut-libur-natal-2023-dan-tahun-baru-2024-djka-berlakukan-tarif-promo-baru-pada-lrt-jabodebek?lang=en_"},
    {"start": "2024-06-01", "end": None, "event_type": "supporting_case_fare_change", "modes": "lrt_jabodebek",
     "detail": "Normal fare Rp5,000 + Rp700/km, caps Rp20,000 peak / Rp10,000 off-peak (KM 67/2023)", "status": "SECONDARY",
     "source_url": "https://ekonomi.bisnis.com/read/20240530/98/1769876/kemenhub-umumkan-skema-tarif-baru-lrt-jabodebek-berlaku-1-juni-2024"},
])
events.insert(0, "event_id", [f"E{i:02d}" for i in range(len(events))])
# ref_events.csv is the EDITABLE source of truth: written once as a seed, then read back.
# To confirm a date, edit its row (status -> VERIFIED or SECONDARY, fill start/end) and rerun.
EV_PATH = REF / "ref_events.csv"
if EV_PATH.exists():
    events = pd.read_csv(EV_PATH, dtype=str)
else:
    events.to_csv(EV_PATH, index=False)
CONFIRMED = {"VERIFIED", "SECONDARY"}

# ----------------------------------------------------------------------------
# 5. dim_calendar
# ----------------------------------------------------------------------------
cal = pd.DataFrame({"date": pd.date_range("2023-01-01", "2026-12-31", freq="D")})
cal["dow"] = cal["date"].dt.dayofweek  # 0=Mon
cal["is_weekend"] = cal["dow"] >= 5
h = holidays.assign(date=pd.to_datetime(holidays["date"]))
nat = set(h.loc[h["holiday_kind"] == "national", "date"])
cuti = set(h.loc[h["holiday_kind"] == "cuti", "date"])
cal["is_national_holiday"] = cal["date"].isin(nat)
cal["is_cuti_bersama"] = cal["date"].isin(cuti)
cal["is_nonworking"] = cal["is_weekend"] | cal["is_national_holiday"] | cal["is_cuti_bersama"]
nw = cal.set_index("date")["is_nonworking"]
prev_nw = nw.shift(1, fill_value=False).values
next_nw = nw.shift(-1, fill_value=False).values
cal["is_bridge_day"] = (~cal["is_nonworking"]) & prev_nw & next_nw  # single working day between non-working days
cal["day_type"] = np.select(
    [cal["is_national_holiday"] | cal["is_cuti_bersama"], cal["dow"] == 6, cal["dow"] == 5],
    ["holiday", "sunday", "saturday"], default="weekday")
# Idulfitri window: holiday/cuti days labelled Idulfitri +/- 7 days (travel period)
idf = h.loc[h["holiday_name"] == "Idulfitri", "date"]
cal["is_idulfitri_window"] = False
for y, g in idf.groupby(idf.dt.year):
    lo, hi = g.min() - pd.Timedelta(days=7), g.max() + pd.Timedelta(days=7)
    cal.loc[cal["date"].between(lo, hi), "is_idulfitri_window"] = True
cal["is_ramadan"] = False
for _, r in ramadan.iterrows():
    cal.loc[cal["date"].between(r["start"], r["end"]), "is_ramadan"] = True
cal["ramadan_status"] = np.where(cal["is_ramadan"], "UNVERIFIED", "")
cal["is_school_holiday"] = pd.NA
for _, r in school.dropna(subset=["start"]).iterrows():
    cal.loc[cal["date"].between(r["start"], r["end"]), "is_school_holiday"] = True
cal["school_holiday_status"] = np.where(cal["is_school_holiday"].fillna(False).astype(bool), "SECONDARY", "UNKNOWN")
# fare promo flags PER MODE, in two tiers:
#   promo_<mode>            confirmed events only (status VERIFIED/SECONDARY)  -> primary feature
#   promo_<mode>_headline   all events incl. HEADLINE_ONLY                     -> sensitivity / outlier explanation
# policy break: pergub33_<mode> = date >= effective date of a VERIFIED/SECONDARY policy_free_fare event
PRIMARY = ["transjakarta", "mrt_jakarta", "lrt_jakarta"]
for m in PRIMARY:
    cal[f"promo_{m}"] = False
    cal[f"promo_{m}_headline"] = False
    cal[f"pergub33_{m}"] = False
cal["event_ids"] = ""
for _, r in events.iterrows():
    if not isinstance(r["start"], str) or r["start"] == "":
        continue
    end = r["end"] if isinstance(r["end"], str) and r["end"] != "" else r["start"]
    mods = [m for m in str(r["modes"]).split("|") if m in PRIMARY]
    if r["event_type"] == "fare_promo":
        span = cal["date"].between(r["start"], end)
        for m in mods:
            cal.loc[span, f"promo_{m}_headline"] = True
            if r["status"] in CONFIRMED:
                cal.loc[span, f"promo_{m}"] = True
        cal.loc[span, "event_ids"] += r["event_id"] + ";"
    if r["event_type"] == "policy_free_fare" and r["status"] in CONFIRMED:
        for m in mods:
            cal.loc[cal["date"] >= r["start"], f"pergub33_{m}"] = True
cal["holiday_source_status"] = cal["date"].dt.year.map({2023: "VERIFIED", 2024: "VERIFIED", 2025: "SECONDARY", 2026: "VERIFIED"})
cal["date"] = cal["date"].dt.strftime("%Y-%m-%d")
cal.to_csv(OUT / "dim_calendar.csv", index=False)

# ----------------------------------------------------------------------------
# 6. Fare policy
# ----------------------------------------------------------------------------
fare = pd.DataFrame([
    {"mode": "transjakarta", "fare_product": "flat_regular", "fare_rp": 3500, "time_band": "all other hours",
     "valid_from": "2005-01-01", "valid_to": "2026-12-31", "legal_basis": "SK Gubernur 1912/2005",
     "status": "SECONDARY", "note": "valid_from approximate (year of SK); change announced for 2027-01-01"},
    {"mode": "transjakarta", "fare_product": "early_morning", "fare_rp": 2000, "time_band": "05:00-07:00",
     "valid_from": None, "valid_to": None, "legal_basis": "to confirm",
     "status": "SECONDARY", "note": "reported 2023 (detik) and 2024 (otodriver); 2025–26 application unconfirmed"},
    {"mode": "transjakarta", "fare_product": "airport_route", "fare_rp": 15000, "time_band": "all",
     "valid_from": "2026-09-01", "valid_to": None, "legal_basis": "Kepgub 685/2026",
     "status": "SECONDARY", "note": "Blok M–Soekarno-Hatta route only; outside 2023–2025 window"},
    {"mode": "mrt_jakarta", "fare_product": "distance_od", "fare_rp": None, "time_band": "all",
     "valid_from": "2019-04-01", "valid_to": None, "legal_basis": "Pergub 34/2019 Lampiran (fixed OD matrix; range of set fares Rp3,000–14,000)",
     "status": "SECONDARY", "note": "Current/historical regime: L_od = U_od = F_od (no adjustment allowed). 78 pairs from detik.com as secondary; JDIH lampiran is an unreadable scan -> verify manually"},
    {"mode": "lrt_jakarta", "fare_product": "flat", "fare_rp": 5000, "time_band": "all",
     "valid_from": "2019-12-01", "valid_to": None, "legal_basis": "Pergub 34/2019",
     "status": "SECONDARY", "note": "Phase 1B extension 2026: check whether flat fare retained"},
    {"mode": "integrated", "fare_product": "jaklingko_cap", "fare_rp": 10000, "time_band": "within 180 min",
     "valid_from": "2022-01-01", "valid_to": None, "legal_basis": "Kepgub 733/2022",
     "status": "SECONDARY", "note": "Rp2,500 + Rp250/km, cap Rp10,000; journey-level, out of model scope"},
])
fare.to_csv(OUT / "dim_fare_policy.csv", index=False)

# MRT station-pair fare matrix (detik.com 2019 table; structure unchanged since 2019 per v1 research)
st = ["Lebak Bulus", "Fatmawati", "Cipete Raya", "Haji Nawi", "Blok A", "Blok M", "Sisingamangaraja",
      "Senayan", "Istora", "Bendungan Hilir", "Setiabudi", "Dukuh Atas", "Bundaran HI"]
upper = [
    [4000, 5000, 6000, 7000, 8000, 9000, 10000, 11000, 12000, 13000, 14000, 14000],
    [4000, 5000, 6000, 7000, 7000, 9000, 9000, 10000, 11000, 12000, 13000],
    [3000, 4000, 5000, 6000, 7000, 8000, 9000, 9000, 10000, 11000],
    [3000, 4000, 5000, 6000, 7000, 8000, 8000, 9000, 10000],
    [3000, 4000, 5000, 6000, 7000, 7000, 8000, 9000],
    [3000, 4000, 5000, 6000, 6000, 7000, 8000],
    [3000, 4000, 5000, 6000, 7000, 7000],
    [3000, 4000, 4000, 5000, 6000],
    [3000, 3000, 4000, 5000],
    [3000, 3000, 4000],
    [3000, 4000],
    [3000],
]
od = []
for i, row in enumerate(upper):
    for k, f in enumerate(row):
        j = i + 1 + k
        od.append({"origin": st[i], "destination": st[j], "stations_apart": j - i, "fare_rp": f,
                   "status": "SECONDARY", "source_url": "https://finance.detik.com/berita-ekonomi-bisnis/d-4484133/daftar-lengkap-tarif-mrt-jakarta-antar-stasiun"})
od = pd.DataFrame(od)
# consistency check: fares should be non-decreasing in distance along each origin row
od["monotonic_flag"] = od.groupby("origin")["fare_rp"].diff().fillna(0) < 0
od.to_csv(OUT / "ref_mrt_od_fare_matrix.csv", index=False)

# ----------------------------------------------------------------------------
# 7. Scenario parameters (NOT observations)
# ----------------------------------------------------------------------------
sp = []
def add(p, vals, unit, basis):
    for v in vals:
        sp.append({"parameter": p, "value": v, "unit": unit, "basis": basis, "kind": "SCENARIO"})
add("alpha", [0.05, 0.10, 0.20], "dimensionless", "policy gain; not estimable")
add("c_up", [0.05], "fraction of F_ref", "A2 upward cap")
add("c_down", [0.10], "fraction of F_ref", "A2 downward cap")
add("beta_reform_band", [0.10, 0.20], "fraction of F_ref", "hypothetical reform band")
add("N_trips_per_month", [40, 44, 60], "trips/person/month", "60 Carruthers et al. 2005; 40 Bogotá quota; 44 = 2x22 (arithmetic)")
add("tau_affordability", [0.06, 0.10, 0.15], "fraction of expenditure", "6% Brazil/Gomide; 10% SA White Paper; 15% Litman")
add("elasticity", [0.0, -0.2, -0.4], "dimensionless", "imported; non-Jakarta")
add("pi_eligible_share", [0.1, 0.2, 0.3, 0.4], "fraction of paying trips", "unobserved")
add("theta_b40_coverage", [0.25, 0.5, 0.75, 1.0], "fraction", "unobserved; theta* reported instead")
add("data_latency_days", [0, 1, 3], "days", "unknown publication lag")
add("mrt_representative_fare", [None], "Rp/trip", "see out/mrt_fare_summary.csv")
pd.DataFrame(sp).to_csv(OUT / "scenario_parameters.csv", index=False)

# MRT representative-fare summary (unweighted over station pairs; NOT an average paid fare)
s = od["fare_rp"]
pd.DataFrame([{"statistic": k, "fare_rp": v} for k, v in {
    "min": s.min(), "p25": s.quantile(.25), "median": s.median(), "mean_unweighted": round(s.mean()),
    "p75": s.quantile(.75), "max": s.max()}.items()]).to_csv(OUT / "mrt_fare_summary.csv", index=False)

print("holidays", len(holidays), "| calendar days", len(cal), "| events", len(events),
      "| MRT OD pairs", len(od), "| non-monotonic pairs", int(od["monotonic_flag"].sum()))
print(pd.read_csv(OUT / "mrt_fare_summary.csv").to_string(index=False))
c = pd.read_csv(OUT / "dim_calendar.csv")
print(c.groupby(c["date"].str[:4])[["is_national_holiday", "is_cuti_bersama", "is_bridge_day", "promo_mrt_jakarta", "promo_mrt_jakarta_headline", "pergub33_transjakarta"]].sum())
