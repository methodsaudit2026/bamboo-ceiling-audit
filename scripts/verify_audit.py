#!/usr/bin/env python3
"""
Standalone verification script for Sections 1-3 of README.md.

Reproduces all OSF-verifiable quantitative claims in Sections 1-3 directly from
the authors' public OSF archive for Lu, Nisbett, & Morris (2020, PNAS)
(osf.io/gnfwp).

Usage:
    python3 scripts/verify_audit.py
    python3 scripts/verify_audit.py --osf-zip /path/to/tgak4.zip
    python3 scripts/verify_audit.py --osf-dir "/path/to/Bamboo Ceiling Data and R Code"
"""

import argparse
import hashlib
import io
import sys
import urllib.error
import urllib.request
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

OSF_ZIP_URL = "https://osf.io/download/tgak4/"
OSF_ROOT = "Bamboo Ceiling Data and R Code"
WAYBACK_OSF_META_URL = (
    "https://web.archive.org/web/20261211134915/"
    "https://api.osf.io/v2/files/5df3e886f7ca8e000a9943ce/"
)
EXPECTED_SHA256 = "89443ffc9e5d32db9b495831275d66c163c210832ffca3d7a13f2e38f2290639"


class OSFLoader:
    """Loads files from an unzipped OSF folder, local zip, or live OSF download."""

    def __init__(self, osf_dir=None, osf_zip=None):
        self.osf_dir = Path(osf_dir) if osf_dir else None
        self.zf = None
        if self.osf_dir is not None:
            return

        if osf_zip is not None:
            self._open_local_zip(Path(osf_zip))
            return

        try:
            print(f"Downloading OSF archive ({OSF_ZIP_URL})...")
            raw = urllib.request.urlopen(OSF_ZIP_URL, timeout=15).read()
            self._load_zip_bytes(raw, source=OSF_ZIP_URL)
        except Exception as exc:
            print(f"Could not download OSF archive ({exc}).", file=sys.stderr)
            print(
                "osf.io/gnfwp was made private on Dec 13, 2026; this repo does not mirror the zip.",
                file=sys.stderr,
            )
            print(
                f"Original Dec 13, 2019 SHA-256 (Wayback metadata: {WAYBACK_OSF_META_URL}): {EXPECTED_SHA256}",
                file=sys.stderr,
            )
            print(
                "If you have a local copy, run: python3 scripts/verify_audit.py --osf-zip /path/to/tgak4.zip",
                file=sys.stderr,
            )
            raise SystemExit(1)

    def _open_local_zip(self, zip_path):
        raw = zip_path.read_bytes()
        self._load_zip_bytes(raw, source=zip_path.name)

    def _load_zip_bytes(self, raw, source):
        zf = zipfile.ZipFile(io.BytesIO(raw))
        sha256 = hashlib.sha256(raw).hexdigest()
        md5 = hashlib.md5(raw).hexdigest()
        print(f"Loaded archive ({source}, {len(raw):,} bytes)")
        print(f"  SHA-256: {sha256}")
        print(f"  MD5:     {md5}")
        if sha256 != EXPECTED_SHA256:
            print(f"  WARNING: SHA-256 differs from expected Dec 13, 2019 OSF zip ({EXPECTED_SHA256})")
        else:
            print(f"  Matches Dec 13, 2019 OSF archive checksum (Wayback metadata: {WAYBACK_OSF_META_URL})")
        self.zf = zf

    def read_text(self, rel_path):
        if self.osf_dir is not None:
            return (self.osf_dir / rel_path).read_text(encoding="utf-8", errors="replace")
        return self.zf.read(f"{OSF_ROOT}/{rel_path}").decode("utf-8", errors="replace")

    def read_csv(self, rel_path):
        if self.osf_dir is not None:
            return pd.read_csv(self.osf_dir / rel_path)
        return pd.read_csv(io.BytesIO(self.zf.read(f"{OSF_ROOT}/{rel_path}")))


def verify_section_1(loader):
    print("=" * 78)
    print("SECTION 1: 2020 PNAS, Study 6a — Undisclosed Group-Selective 8 - x Inversion")
    print("=" * 78)

    rhist = loader.read_text("Study 6a/.Rhistory").splitlines()
    print("\nVerbatim Study 6a/.Rhistory lines 183-189:")
    for i in range(182, 189):
        print(f"  L{i+1}: {rhist[i]}")

    rscript = loader.read_text("Study 6a/Study 6a Self-Reported Prejudice.R")
    print(f"\nContains '8 -' in public Study 6a R script: {'8 -' in rscript}")

    df = loader.read_csv("Study 6a/Study 6a Self-Reported Prejudice.csv")
    df["Prejudice"] = df[["Prejudice_1", "Prejudice_2"]].mean(axis=1)
    flipped = df["Ethnicity"].isin(["East Asian", "South Asian"])

    df["raw_P1"] = np.where(flipped, 8 - df["Prejudice_1"], df["Prejudice_1"])
    df["raw_P2"] = np.where(flipped, 8 - df["Prejudice_2"], df["Prejudice_2"])
    df["raw_Prejudice"] = df[["raw_P1", "raw_P2"]].mean(axis=1)

    print("\nAll 6 group means (Chart 1, Panel A):")
    for eth in ["White", "Latino", "Other", "East Asian", "South Asian", "Black"]:
        g = df[df["Ethnicity"] == eth]
        print(f"  {eth:12s} (n={len(g):3d}): raw M = {g['raw_Prejudice'].mean():.2f} | published M = {g['Prejudice'].mean():.2f}")

    ea_pub = df.loc[df["Ethnicity"] == "East Asian", "Prejudice"]
    sa_pub = df.loc[df["Ethnicity"] == "South Asian", "Prejudice"]
    t_pub, p_pub = stats.ttest_ind(sa_pub, ea_pub, equal_var=True)

    ea_raw = df.loc[df["Ethnicity"] == "East Asian", "raw_Prejudice"]
    sa_raw = df.loc[df["Ethnicity"] == "South Asian", "raw_Prejudice"]
    t_raw, p_raw = stats.ttest_ind(sa_raw, ea_raw, equal_var=True)

    print(f"\nEast Asian vs. South Asian Student t-test:")
    print(f"  Published (after 8 - x): SA {sa_pub.mean():.2f} vs. EA {ea_pub.mean():.2f}, t({len(ea_pub)+len(sa_pub)-2}) = {t_pub:+.2f}, p = {p_pub:.4f}")
    print(f"  Un-flipped (raw data):   EA {ea_raw.mean():.2f} vs. SA {sa_raw.mean():.2f}, t({len(ea_raw)+len(sa_raw)-2}) = {t_raw:+.2f}, p = {p_raw:.4f}")

    # P1 - P2 item-difference sign-flip test
    df["pub_diff"] = df["Prejudice_1"] - df["Prejudice_2"]
    df["raw_diff"] = df["raw_P1"] - df["raw_P2"]

    unflipped_diff = df.loc[~flipped, "pub_diff"]
    flipped_diff = df.loc[flipped, "pub_diff"]
    undone_diff = df.loc[flipped, "raw_diff"]

    t_unflip_0, p_unflip_0 = stats.ttest_1samp(unflipped_diff, 0.0)
    t_sign, p_sign = stats.ttest_ind(flipped_diff, unflipped_diff, equal_var=False)
    t_undo, p_undo = stats.ttest_ind(undone_diff, unflipped_diff, equal_var=False)

    print(f"\nPrejudice_1 - Prejudice_2 sign-flip fingerprint (Chart 1, Panel B):")
    print(f"  Un-flipped groups (n={len(unflipped_diff)}): mean = {unflipped_diff.mean():+.2f} (1-sample t={t_unflip_0:+.2f}, p={p_unflip_0:.2e})")
    for eth in ["White", "Latino", "Other", "Black", "East Asian", "South Asian"]:
        g = df[df["Ethnicity"] == eth]
        print(f"    {eth:12s} (n={len(g):3d}): published P1-P2 = {g['pub_diff'].mean():+.2f} | un-flipped P1-P2 = {g['raw_diff'].mean():+.2f}")
    print(f"  Published EA/SA vs. all other groups: Welch t = {t_sign:+.2f}, p = {p_sign:.2e}")
    print(f"  After undoing 8 - x on EA/SA:         Welch t = {t_undo:+.2f}, p = {p_undo:.3f}")


def verify_section_2(loader):
    print("\n" + "=" * 78)
    print("SECTION 2: 2020 PNAS, Study 5 — Unreported Exclusion of Spring 2018")
    print("=" * 78)

    rhist = loader.read_text("Study 4/.Rhistory").splitlines()
    print("\nVerbatim Study 4/.Rhistory lines 229-232:")
    for i in range(228, 232):
        print(f"  L{i+1}: {rhist[i]}")

    print("\nVerbatim Study 4/.Rhistory lines 238-248 (sequential A-I relabeling skipping Spring 2018):")
    for i in range(237, 248):
        print(f"  L{i+1}: {rhist[i]}")

    s4 = loader.read_csv("Study 4/Study 4 MBA Leader Nomination.csv")
    sem_labels = {"A": "Fall 2016", "B": "Spring 2017", "C": "Fall 2017", "D": "Spring 2018"}
    print("\nStudy 4 per-semester East Asian vs. South Asian leader nominations (Chart 2):")
    for code, name in sem_labels.items():
        g = s4[s4["Semester"] == code]
        ea = g.loc[g["Ethnicity"] == "East Asian", "Leader_Nominations"]
        sa = g.loc[g["Ethnicity"] == "South Asian", "Leader_Nominations"]
        _, p_val = stats.ttest_ind(ea, sa, equal_var=False)
        print(f"  Sem {code} ({name:11s}, n={len(g):3d}): EA M={ea.mean():.2f} (n={len(ea):2d}) | SA M={sa.mean():.2f} (n={len(sa):2d}) | Welch p={p_val:.3f}")


def _tipi_and_assert(df):
    return {
        "Assert": df[["Assert_1", "Assert_2", "Assert_3"]].mean(axis=1).mean(),
        "Age": df["Age"].mean(),
        "Male": df["Male"].mean(),
        "SES": df["SES"].mean(),
        "O": ((df["TIPI_5"]) + (8 - df["TIPI_10"])).mean() / 2,
        "C": ((df["TIPI_3"]) + (8 - df["TIPI_8"])).mean() / 2,
        "E": ((df["TIPI_1"]) + (8 - df["TIPI_6"])).mean() / 2,
        "A": ((df["TIPI_7"]) + (8 - df["TIPI_2"])).mean() / 2,
        "ES": ((df["TIPI_9"]) + (8 - df["TIPI_4"])).mean() / 2,
    }


def verify_section_3(loader):
    print("\n" + "=" * 78)
    print("SECTION 3: Cohort Recycling (2020 PNAS / 2022 JPSP / 2024 JAP) & 1,320 Overlap")
    print("=" * 78)

    s4 = loader.read_csv("Study 4/Study 4 MBA Leader Nomination.csv")
    s5 = loader.read_csv("Study 5/Study 5 MBA Leader Election.csv")

    # 1. Exact 18-column row-by-row overlap between Study 4 and Study 5
    common18 = [
        "Ethnicity", "Age", "Male", "US_Born", "SES",
        "Assert_1", "Assert_2", "Assert_3",
    ] + [f"TIPI_{i}" for i in range(1, 11)]

    s4c, s5c = s4.copy(), s5.copy()
    for c in ["Assert_1", "Assert_2", "Assert_3"]:
        s4c[c] = s4c[c].round(4)
        s5c[c] = s5c[c].round(4)

    s4f = s4c[common18].fillna(-999).copy()
    s5f = s5c[common18].fillna(-999).copy()
    for c in common18[1:]:
        s4f[c] = s4f[c].astype(float)
        s5f[c] = s5f[c].astype(float)
    s4f["idx4"], s4f["Sem4"] = s4c.index, s4c["Semester"]
    s5f["idx5"], s5f["Sem5"] = s5c.index, s5c["Semester"]
    merged = pd.merge(s4f, s5f, on=common18, how="inner")
    n_overlap = int(merged["idx4"].nunique())

    claimed_n = 1725 + 1675 + 1263 + 1523 + 3639 + 470 + 339 + 396
    print(f"\n1) 2020 PNAS Study 4 (n={len(s4)}) vs. Study 5 (n={len(s5)}):")
    print(f"   Exact 18-variable matches: {n_overlap} / {len(s4)} ({100 * n_overlap / len(s4):.1f}%)")
    print(f"   Sum of printed Study 2-7 Ns: {claimed_n:,} (double-counts {n_overlap:,} students)")
    print("   Semester cross-tab of matched students:")
    print(pd.crosstab(merged["Sem4"], merged["Sem5"]).to_string())

    # 2. Study 5 Sem F + G (N=774) vs. 2024 JAP, Study 1 (N=774, pp. 242-243)
    fg = s5[s5["Semester"].isin(["F", "G"])].copy()
    focal = ["East Asian", "South Asian", "White", "Latino", "Black", "Middle Easterner"]
    fg["EA"] = np.where(fg["Ethnicity"] == "East Asian", 1, np.where(fg["Ethnicity"].isin(focal), 0, np.nan))
    fg["Foreign"] = 1 - fg["US_Born"]

    jap_eth = {
        "White": "50.0%", "East Asian": "19.6%", "Latino": "9.0%",
        "South Asian": "8.4%", "Black": "4.1%", "Middle Easterner": "3.1%",
    }
    print(f"\n2) 2020 PNAS Study 5 Sem F+G (n={len(fg)}; F={(s5['Semester']=='F').sum()}, G={(s5['Semester']=='G').sum()}) vs. 2024 JAP Study 1 (N=774, pp. 242-243):")
    print(f"   Age:           {fg['Age'].mean():.2f} (SD {fg['Age'].std():.2f})  [2024 JAP: 28.05 (SD 2.59)]")
    print(f"   Male:          {fg['Male'].mean()*100:.2f}%          [2024 JAP: 61.2%]")
    print(f"   US-born:       {fg['US_Born'].mean()*100:.2f}%          [2024 JAP: 49.0%]")
    print("   Ethnic shares (Sem F+G vs. 2024 JAP p. 242):")
    for eth, bench in jap_eth.items():
        print(f"     {eth:18s}: {(fg['Ethnicity']==eth).mean()*100:5.2f}%  [2024 JAP: {bench}]")
    print(f"   Demographic correlations (EA coded on 2024 JAP's 6 focal groups, n={int(fg['EA'].notna().sum())}; others n={len(fg)}):")
    print(f"     r(EA, Male)     = {fg['EA'].corr(fg['Male']):+.2f}  [2024 JAP Table 1: -.11]")
    print(f"     r(EA, Age)      = {fg['EA'].corr(fg['Age']):+.2f}  [2024 JAP Table 1: +.14]")
    print(f"     r(EA, Foreign)  = {fg['EA'].corr(fg['Foreign']):+.2f}  [2024 JAP Table 1: +.34]")
    print(f"     r(Male, Age)    = {fg['Male'].corr(fg['Age']):+.2f}  [2024 JAP Table 1: +.14]")
    print(f"     r(Male, Foreign)= {fg['Male'].corr(fg['Foreign']):+.2f}  [2024 JAP Table 1: +.01]")
    print(f"     r(Age, Foreign) = {fg['Age'].corr(fg['Foreign']):+.2f}  [2024 JAP Table 1: +.08]")
    # Pooled 2022 JPSP Studies 2-3 (N=202, 3 sections + N=560, 8 sections) checks:
    jpsp_gmat = (87.27 * 202 + 90.56 * 560) / (202 + 560)
    jpsp_nom = (3.43 * 202 + 3.65 * 560) / (202 + 560)
    print(f"   Pooled 2022 JPSP Studies 2-3 (3 + 8 = 11 sections; N=762) vs. 2024 JAP Study 1:")
    print(f"     Sections:         11     [2024 JAP: 11]")
    print(f"     GMAT/GRE Verbal:  {jpsp_gmat:.2f}  [2024 JAP Table 1: 89.68]")
    print(f"     Leader Nom.:      {jpsp_nom:.2f}   [2024 JAP Table 1: 3.54]")

    # 3. Study 5 Sem G & Sem F vs. 2022 JPSP Studies 2 (Table 4) & 3 (Table 8)
    print("\n3) 2020 PNAS Study 5 Sem G & Sem F vs. 2022 JPSP Studies 2 (Table 4, N=202) & 3 (Table 8, N=560):")
    s5_g = _tipi_and_assert(s5[s5["Semester"] == "G"])
    s5_f = _tipi_and_assert(s5[s5["Semester"] == "F"])
    s4_b_nom = s4.loc[s4["Semester"] == "B", "Leader_Nominations"].mean()
    s5_f_elec = s5.loc[s5["Semester"] == "F", "ClusterLeader"].mean()

    jpsp2 = {"Assert": 5.63, "Age": 28.20, "Male": 0.64, "SES": 8.11, "O": 5.29, "C": 5.43, "E": 4.62, "A": 5.14, "ES": 5.09}
    jpsp3 = {"Assert": 5.63, "Age": 27.97, "Male": 0.60, "SES": 8.23, "O": 5.21, "C": 5.65, "E": 4.64, "A": 5.03, "ES": 5.03}

    print(f"   Study 2 (9 shared vars + S4 Sem B Leader Nominations = {s4_b_nom:.2f} vs. JPSP 3.43):")
    for k in ["Assert", "Age", "Male", "SES", "O", "C", "E", "A", "ES"]:
        print(f"     {k:6s}: OSF Sem G = {s5_g[k]:5.2f} | 2022 JPSP Study 2 = {jpsp2[k]:5.2f} (diff = {s5_g[k]-jpsp2[k]:+.2f})")

    print(f"   Study 3 (10 shared vars incl. Elected = {s5_f_elec:.2f} vs. JPSP 0.16):")
    for k in ["Assert", "Age", "Male", "SES", "O", "C", "E", "A", "ES"]:
        print(f"     {k:6s}: OSF Sem F = {s5_f[k]:5.2f} | 2022 JPSP Study 3 = {jpsp3[k]:5.2f} (diff = {s5_f[k]-jpsp3[k]:+.2f})")


def main():
    parser = argparse.ArgumentParser(description="Verify Sections 1-3 of README.md from osf.io/gnfwp or a local copy.")
    parser.add_argument("--osf-dir", default=None, help="Path to unzipped 'Bamboo Ceiling Data and R Code' folder.")
    parser.add_argument("--osf-zip", default=None, help="Path to a local copy of tgak4.zip.")
    args = parser.parse_args()

    loader = OSFLoader(osf_dir=args.osf_dir, osf_zip=args.osf_zip)
    verify_section_1(loader)
    verify_section_2(loader)
    verify_section_3(loader)


if __name__ == "__main__":
    main()
