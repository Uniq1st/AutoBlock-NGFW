#!/usr/bin/env python3
import argparse
import pandas as pd
import joblib
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import IsolationForest
from pathlib import Path

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--features")
    parser.add_argument("--out")
    args = parser.parse_args()

    df = pd.read_csv(args.features)
    X = df[["pkt_count","pkt_mean_len","iat_mean"]].values

    scaler = StandardScaler()
    Xs = scaler.fit_transform(X)

    model = IsolationForest(n_estimators=200, contamination=0.01, random_state=42)
    model.fit(Xs)

    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    joblib.dump({"scaler": scaler, "model": model}, args.out)

    print("[+] Model saved:", args.out)

if __name__ == "__main__":
    main()
