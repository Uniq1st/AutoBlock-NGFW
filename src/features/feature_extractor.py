#!/usr/bin/env python3
"""
Aggregate packet capture JSON(s) to per-src feature CSV.
Usage:
  python3 src/features/feature_extractor.py --input data/raw/*.json --output data/processed/features.csv
Produces:
  data/processed/features.csv with columns: src,pkt_count,pkt_mean_len,iat_mean
"""
import argparse, glob, json
from pathlib import Path
import pandas as pd

def load_json_files(patterns):
    rows = []
    for p in patterns:
        for fp in glob.glob(p):
            with open(fp) as fh:
                try:
                    data = json.load(fh)
                except Exception as e:
                    print(f"[!] Failed to load {fp}: {e}")
                    continue
                for r in data:
                    # ensure required fields exist
                    if isinstance(r, dict) and 'src' in r and 'len' in r and 'ts' in r:
                        rows.append(r)
    return rows

def compute_features(rows):
    if not rows:
        return None
    df = pd.DataFrame(rows)
    # normalize and sort
    df['ts'] = pd.to_datetime(df['ts'], unit='s')
    df = df.sort_values('ts')
    # inter-arrival time per src
    df['iat'] = df.groupby('src')['ts'].diff().dt.total_seconds().fillna(0)
    # aggregate per src
    agg = df.groupby('src').agg(
        pkt_count=('len','count'),
        pkt_mean_len=('len','mean'),
        iat_mean=('iat','mean')
    ).reset_index()
    agg = agg[['src','pkt_count','pkt_mean_len','iat_mean']]
    return agg

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", nargs="+", default=["data/raw/*.json"])
    parser.add_argument("--output", default="data/processed/features.csv")
    args = parser.parse_args()

    patterns = args.input
    rows = load_json_files(patterns)
    if not rows:
        print("[!] No valid rows found in input files:", patterns)
        return
    features = compute_features(rows)
    Path(args.output).parent.mkdir(parents=True, exist_ok=True)
    features.to_csv(args.output, index=False)
    print("[+] Wrote features to", args.output)
    print(features.head().to_string())

if __name__ == "__main__":
    main()
