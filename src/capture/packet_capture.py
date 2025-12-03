#!/usr/bin/env python3
# Uses Scapy to capture packets and store in JSON
import argparse, json, time
from pathlib import Path
from scapy.all import sniff, IP, TCP, UDP

OUT_DIR = Path("data/raw")
OUT_DIR.mkdir(parents=True, exist_ok=True)

def to_record(pkt):
    if IP not in pkt:
        return None
    ip = pkt[IP]
    rec = {
        "ts": float(pkt.time),
        "src": ip.src,
        "dst": ip.dst,
        "proto": ip.proto,
        "len": len(pkt)
    }
    if TCP in pkt:
        rec.update({"sport": pkt[TCP].sport, "dport": pkt[TCP].dport})
    elif UDP in pkt:
        rec.update({"sport": pkt[UDP].sport, "dport": pkt[UDP].dport})
    return rec

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--iface", required=True)
    parser.add_argument("--timeout", type=int, default=60)
    args = parser.parse_args()

    print(f"[+] Capturing on {args.iface} for {args.timeout}s")
    records = []

    def handler(pkt):
        rec = to_record(pkt)
        if rec:
            records.append(rec)

    sniff(iface=args.iface, prn=handler, timeout=args.timeout)
    fname = OUT_DIR / f"capture_{int(time.time())}.json"
    with open(fname, "w") as f:
        json.dump(records, f)
    print(f"[+] Saved {fname}")

if __name__ == "__main__":
    main()
