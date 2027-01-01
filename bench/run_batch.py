#!/usr/bin/env python3
"""Launch codex exec for several run dirs in parallel and record timing meta."""
import json, os, subprocess, sys, time, datetime, hashlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CODEX_HOME = os.path.join(ROOT, ".codex-home")

def now_iso():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()

def main(dirs):
    procs = []
    t0 = time.time() + 0.5  # shared barrier
    for d in dirs:
        run_dir = os.path.join(ROOT, d)
        prompt_path = os.path.join(run_dir, "prompt.txt")
        prompt = open(prompt_path, encoding="utf-8").read()
        meta = {
            "group": d,
            "model": "gpt-6.3-astra",
            "effort": "high",
            "codex_home": CODEX_HOME,
            "prompt_sha256": hashlib.sha256(prompt.encode()).hexdigest(),
            "prompt_chars": len(prompt),
            "start_iso": now_iso(),
            "start_epoch": None,
            "end_iso": None,
            "end_epoch": None,
            "duration_s": None,
            "exit_code": None,
        }
        cmd = [
            "codex", "exec", "--json",
            "--model", "gpt-6.3-astra",
            "--effort", "high",
            "--skip-git-repo-check",
            "--no-read-memories",
            "-C", run_dir,
            "-o", os.path.join(run_dir, "codex-final.txt"),
            "-",
        ]
        env = os.environ.copy()
        env["CODEX_HOME"] = CODEX_HOME
        out = open(os.path.join(run_dir, "codex-events.jsonl"), "wb")
        err = open(os.path.join(run_dir, "codex-stderr.log"), "wb")
        delay = max(0.0, t0 - time.time())
        time.sleep(delay)
        p = subprocess.Popen(cmd, cwd=run_dir, stdin=subprocess.PIPE,
                             stdout=out, stderr=err, env=env, start_new_session=True)
        p.stdin.write(prompt.encode("utf-8"))
        p.stdin.close()
        meta["start_epoch"] = time.time()
        meta["start_iso"] = now_iso()
        procs.append((d, run_dir, p, meta, out, err))
        print(f"started {d} pid={p.pid} at {meta['start_iso']}", flush=True)

    for d, run_dir, p, meta, out, err in procs:
        rc = p.wait()
        end = time.time()
        out.close(); err.close()
        meta["end_epoch"] = end
        meta["end_iso"] = now_iso()
        meta["duration_s"] = round(end - meta["start_epoch"], 2)
        meta["exit_code"] = rc
        with open(os.path.join(run_dir, "meta.json"), "w", encoding="utf-8") as f:
            json.dump(meta, f, ensure_ascii=False, indent=2)
        print(f"done {d} rc={rc} duration={meta['duration_s']}s", flush=True)

if __name__ == "__main__":
    main(sys.argv[1:])
