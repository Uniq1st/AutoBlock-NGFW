import csv, time, requests, argparse
# # from appviewx.appviewx_client import AppViewXClient

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--features")
    parser.add_argument("--threshold", type=float, default=-0.2)
    parser.add_argument("--consecutive", type=int, default=2)
    parser.add_argument("--dryrun", action="store_true")
    args = parser.parse_args()

    # client = AppViewXClient(dryrun=args.dryrun)
    counter = {}

    while True:
        with open(args.features) as f:
            r = csv.DictReader(f)
            for row in r:
                src = row["src"]
                res = requests.post(
                    "http://127.0.0.1:9000/score",
                    json={
                        "pkt_count": float(row["pkt_count"]),
                        "pkt_mean_len": float(row["pkt_mean_len"]),
                        "iat_mean": float(row["iat_mean"])
                    },
                    timeout=5
                ).json()

                if res["is_anomaly"] and res["score"] < args.threshold:
                    counter[src] = counter.get(src, 0) + 1
                    if counter[src] >= args.consecutive:
                        print("[+] Blocking:", src)
                        client.push_block_rule(src)
                        counter[src] = 0
                else:
                    counter[src] = 0

        time.sleep(5)

if __name__ == "__main__":
    main()
