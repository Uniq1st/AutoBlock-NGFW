import json, time

class AppViewXClient:
    def __init__(self, dryrun=True):
        self.dryrun = dryrun

    def push_block_rule(self, ip):
        if self.dryrun:
            print(f"[DRYRUN] Block rule for {ip}")
            with open("logs/actions.log","a") as f:
                f.write(f"{time.asctime()} - BLOCK {ip}\n")
        else:
            # Placeholder for real AppViewX API
            print("[REAL] Would push rule:", ip)
