#!/usr/bin/env python3
"""Measure a stress stage on the FI server: TPS (gametime delta), RSS/CPU, probe rates, JFR.
Usage: measure-stage.py <stage> <seconds>
Writes as its stdout; appends one summary line into /root/qa-stress-srv/qa-results.csv
"""
import os, re, socket, struct, subprocess, sys, time

HOST, PORT, PASS = "127.0.0.1", 25942, "thermabssyt"

def pkt(rid, ttype, payload):
    data = struct.pack("<ii", rid, ttype) + payload.encode("utf8") + b"\x00\x00"
    return struct.pack("<i", len(data)) + data

def read_pkt(s):
    ln = struct.unpack("<i", s.recv(4))[0]
    buf = b""
    while len(buf) < ln:
        buf += s.recv(ln - len(buf))
    rid, t = struct.unpack("<ii", buf[:8])
    return rid, t, buf[8:-2].decode("utf8", "replace")

def rcon(cmds):
    s = socket.create_connection((HOST, PORT), timeout=60)
    s.sendall(pkt(1, 3, PASS)); read_pkt(s)
    out = []
    for c in cmds:
        s.sendall(pkt(2, 2, c))
        out.append(read_pkt(s)[2])
    s.close()
    return out

def java_pid():
    for d in os.listdir("/proc"):
        if not d.isdigit():
            continue
        try:
            with open(f"/proc/{d}/cmdline", "rb") as f:
                cmd = f.read().decode("utf8", "replace").replace("\x00", " ")
        except OSError:
            continue
        if "java" in cmd.split(" ")[0] or cmd.startswith("/usr/lib/jvm"):
            if "-Xmx5g" in cmd:
                return d
    return None

def snapshot(pid):
    rss = 0
    try:
        with open(f"/proc/{pid}/status", "r") as f:
            for line in f:
                if line.startswith("VmRSS:"):
                    rss = int(line.split()[1])  # kB
    except OSError:
        pass
    ticks = []
    try:
        with open(f"/proc/{pid}/stat", "r") as f:
            st = f.read().rsplit(")", 1)[-1].split()
        ut, stt = int(st[11]), int(st[12])  # utime, stime (HZ=100)
        ticks = [ut, stt]
    except OSError:
        pass
    return rss, ticks

def main():
    stage = sys.argv[1]
    dur = int(sys.argv[2]) if len(sys.argv) > 2 else 60
    pid = java_pid()
    if not pid:
        print("ERR no java pid")
        return 1
    gt0 = int(re.search(r"(\d+)", rcon(["time query gametime"])[0]).group(1))
    rss0, ticks0 = snapshot(pid)
    jfr = f"/root/qa-stress-srv/jfr-{stage}.jfr"
    started = time.time()
    subprocess.run(["jcmd", pid, "JFR.start", f"name={stage[:24]}", f"duration={dur}s",
                    f"filename={jfr}", "settings=profile"],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    # keep item stages fed (chest at -3,66,z)
    item_rows = {"item100": 400, "item500": 450, "item1000": 520}
    if stage in item_rows:
        rcon([f"data merge block -3 66 {item_rows[stage]} {{Items:[{{Slot:0b,id:\"minecraft:stick\",count:512}},{{Slot:1b,id:\"minecraft:stick\",count:512}},{{Slot:2b,id:\"minecraft:stick\",count:512}},{{Slot:3b,id:\"minecraft:stick\",count:512}}]}}"])
    time.sleep(dur)
    wall = time.time() - started
    gt1 = int(re.search(r"(\d+)", rcon(["time query gametime"])[0]).group(1))
    rss1, ticks1 = snapshot(pid)
    ticks = [ticks1[i] - ticks0[i] for i in range(2)]
    cpu_pct = 100.0 * sum(ticks) / 100 / wall if wall > 0 else 0
    tps = (gt1 - gt0) / wall if wall > 0 else 0
    print(f"RESULT stage={stage} seconds={wall:.1f} gametime=({gt0}->{gt1}) tps={tps:.3f} "
          f"rss_start_kB={rss0} rss_kB={rss1} cpu_pct={cpu_pct:.1f} jfr={jfr} pid={pid}")
    with open("/root/qa-stress-srv/qa-results.csv", "a") as f:
        f.write(f"{stage},{wall:.1f},{tps:.3f},{rss0},{rss1},{cpu_pct:.2f},{pid}\n")
    return 0

if __name__ == "__main__":
    sys.exit(main())
