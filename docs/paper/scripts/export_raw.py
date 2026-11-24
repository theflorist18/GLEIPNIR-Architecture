"""Raw data release of the analysed runs of campaigns 6-8: one zip file per campaign archive.

Each zip holds the run folders that c68.manifests() selects (the 738 analysed runs), file for file as the benchmark
wrote them: manifest.json, run.json, audit.json (not in the per-operation runs), anchoring.json (anchored variants),
parallel-c<n>.yaml (Parallel), checkpoints.jsonl and, per round, round.json, bench.yaml, caliper.log, report.html and
the per-worker transaction logs tx-w*.jsonl. It also holds the archive's clock.jsonl (clock probes) and
campaign.json. The absolute path of the local checkout (a Windows checkout whose benchmark ran in WSL) is replaced by
<repo>; nothing else changes. SHA256SUMS.txt lists the zip files.

Timestamps: tx-w*.jsonl tCreate / tFinal (Caliper's Date.now(), ms since the epoch, the VM's CLOCK_REALTIME);
anchoring.json enqueuedAtMs per leaf and openedAt / closedAt / committedAt per batch (the merkle-batcher's Date.now());
audit.json per-case audit times (process.hrtime); clock.jsonl VM uptime and VM minus host clock per probe.

  python export_raw.py <out dir> [archive ...]
"""
import collections
import concurrent.futures
import hashlib
import os
import sys
import zipfile

import c68

CAMPAIGN_FILES = ("clock.jsonl", "campaign.json")


def local_roots():
    """The local checkout as the benchmark wrote it: Windows, JSON-escaped Windows, WSL and HTML-escaped WSL forms."""
    win = os.path.abspath(c68.ROOT).replace("\\", "/").rstrip("/")            # e.g. C:/work/GLEIPNIR
    wsl = "/mnt/" + win[0].lower() + win[2:]                                     # e.g. /mnt/c/work/GLEIPNIR
    forms = [(wsl, "<repo>"), (wsl.replace("/", "&#x2F;"), "&lt;repo&gt;"), (win, "<repo>"),
             (win.replace("/", "\\"), "<repo>"), (win.replace("/", "\\\\"), "<repo>")]
    return [(a.encode(), b.encode()) for a, b in forms]


def run_dirs():
    """-> {archive: [run path relative to the archive]} for every analysed run (an e3a base ladder and its climb are
    two runs)."""
    out = collections.defaultdict(list)
    for exp in c68.SOURCES:
        for _, m in c68.manifests(exp):
            rel = f"{exp}/{m['runId'].split('/', 1)[1]}"            # runId = <exp>/<variant>/<level>/r<k>
            if rel not in out[m["_dir"]]:
                out[m["_dir"]].append(rel)
    return out


def pack(archive, rels, out):
    """One archive's zip. Every file is scrubbed and then checked: no trace of the local path may remain."""
    scrub = local_roots()
    path = os.path.join(out, f"gleipnir-raw-{archive}.zip")
    files = 0
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as z:
        items = [(f"{c68.DATA}/{archive}/{f}", f"{archive}/{f}") for f in CAMPAIGN_FILES
                 if os.path.exists(f"{c68.DATA}/{archive}/{f}")]
        for rel in rels:
            for root, _, names in os.walk(f"{c68.DATA}/{archive}/{rel}"):
                for n in sorted(names):
                    src = os.path.join(root, n)
                    items.append((src, os.path.relpath(src, c68.DATA).replace(os.sep, "/")))
        for src, arc in items:
            with open(src, "rb") as fh:
                data = fh.read()
            for a, b in scrub:
                data = data.replace(a, b)
            low = data.lower()
            assert not any(a.lower() in low for a, _ in scrub), f"{arc}: the local path is still in the file"
            z.writestr(arc, data)
            files += 1
    return archive, len(rels), files, path


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for block in iter(lambda: fh.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def main(out, only):
    os.makedirs(out, exist_ok=True)
    runs = run_dirs()
    assert sum(map(len, runs.values())) == 738, {a: len(r) for a, r in runs.items()}
    todo = {a: r for a, r in runs.items() if not only or a in only}
    with concurrent.futures.ProcessPoolExecutor(max_workers=len(todo)) as ex:
        done = list(ex.map(pack, todo, todo.values(), [out] * len(todo)))
    with open(os.path.join(out, "SHA256SUMS.txt"), "w", encoding="utf-8", newline="\n") as fh:
        for archive, nruns, nfiles, path in sorted(done):
            fh.write(f"{sha256(path)}  {os.path.basename(path)}\n")
            print(f"{os.path.basename(path)}: {nruns} runs, {nfiles} files, {os.path.getsize(path) / 1e6:.1f} MB")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2:])
