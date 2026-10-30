#!/usr/bin/env python3
"""Build stress stages on the FI server via RCON. Usage: build-stage.py <stage> [clean]
Stages: item100 item500 item1000 fluid100 fluid500 fluid1000 energy100 energy500 energy1000
        cryo1 cryo4 cryo7 cryo12  (cryoN = N nets x 300 superconductor pipes) / clean
Geometry (all at y=66, above air, spaced rows):
  item nets:  chest x=-3, duct0 x=-2 (servo west facing chest), pipes x=-1..n, barrel x=n+2
              z rows: item100=400, item500=450, item1000=520
  fluid nets: fluid_fountain x=-1 (Push via data merge), pipes x=0..n, drain x=n+1
              z rows: fluid100=600, fluid500=650, fluid1000=710
  energy nets: fountain x=-1, pipes x=0..n, drain east x=n+1, drain x=n+2
               z rows: energy100=800, energy500=850, energy1000=910
  cryo nets:  fountain x=-1, superconductor pipes x=0..299, drain x=300
              z rows: 30 + i*12 (i=0..11)
"""
import socket, struct, sys, time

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

def send_all(cmds):
    s = socket.create_connection((HOST, PORT), timeout=120)
    s.sendall(pkt(1, 3, PASS))
    rid, _, _ = read_pkt(s)
    if rid == -1:
        print("AUTH-FAIL"); sys.exit(2)
    out = []
    for c in cmds:
        s.sendall(pkt(2, 2, c))
        out.append(read_pkt(s)[2])
    s.close()
    return out

ITEM_ROWS = {"item100": 400, "item500": 450, "item1000": 520}
FLUID_ROWS = {"fluid100": 600, "fluid500": 650, "fluid1000": 710}
ENERGY_ROWS = {"energy100": 800, "energy500": 850, "energy1000": 910}
ITEM_KIND = {"item100": "thermaducts:item_duct_basic",
             "item500": "thermaducts:item_duct_dense",
             "item1000": "thermaducts:item_duct_fast"}
FLUID_KIND = {"fluid100": "thermaducts:fluid_duct_basic",
              "fluid500": "thermaducts:fluid_duct_energy",
              "fluid1000": "thermaducts:fluid_duct_super"}

def stage_cmds(stage):
    def row_force(zmin, zmax):
        # forceload is hard-capped at 256 chunks per command in MC 26.1.2 (ldc2 256l)
        # -> add narrow per-row strips (<= 2 z-chunks tall) instead of one wide box.
        c = []
        z = zmin
        while z <= zmax:
            c.append(f"forceload add -32 {z} 340 {min(z + 1, zmax)}")
            z += 2
        return c
    c = []
    def clear(zmin, zmax, xmax=310):
        c.append(f"kill @e[type=minecraft:item,x=0,y=60,z={zmin},dx={xmax},dy=8,dz={zmax-zmin}]")
        c.append(f"fill -6 64 {zmin-4} {xmax} 72 {zmax+4} minecraft:air")
    if stage in ITEM_ROWS:
        kind = ITEM_KIND[stage]
        n = int(stage.replace("item", ""))
        z = ITEM_ROWS[stage]
        c += row_force(z - 4, z + 6)
        clear(z, z + 2)
        c += [f"setblock -3 66 {z} minecraft:chest",
              f"setblock -2 66 {z} {kind}",
              f"fill -1 66 {z} {n} 66 {z} {kind}",
              f"setblock {n+1} 66 {z} {kind}",
              f"setblock {n+2} 66 {z} minecraft:barrel",
              f"data merge block -2 66 {z} {{thermaductsData:{{Connections:[B;0b,0b,0b,0b,0b,0b],AttachmentsWrapper:{{list:[{{}},{{}},{{}},{{}},{{Id:\"thermaducts:servo_item\",TierIndex:4,RedstoneMode:0,IsPowered:true}},{{}}]}}}}}}"]
        slots = ",".join([f"{{Slot:{s}b,id:\"minecraft:stick\",count:512}}" for s in range(27)])
        c += [f"data merge block -3 66 {z} {{Items:[{slots}]}}",
              f"ITEMCHEST -3 66 {z}"]
    elif stage in FLUID_ROWS:
        kind = FLUID_KIND[stage]
        n = int(stage.replace("fluid", ""))
        z = FLUID_ROWS[stage]
        c += row_force(z - 4, z + 6)
        clear(z, z + 2)
        c += [f"setblock -1 66 {z} therma_probe:fluid_fountain",
              f"fill 0 66 {z} {n} 66 {z} {kind}",
              f"setblock {n+1} 66 {z} therma_probe:fluid_drain",
              f"data merge block -1 66 {z} {{Push:1b}}"]
    elif stage in ENERGY_ROWS:
        n = int(stage.replace("energy", ""))
        z = ENERGY_ROWS[stage]
        c += row_force(z - 4, z + 6)
        clear(z, z + 2)
        c += [f"setblock -1 66 {z} therma_probe:fountain",
              f"fill 0 66 {z} {n} 66 {z} thermaducts:energy_duct_basic",
              f"setblock {n+1} 66 {z} therma_probe:drain",
              f"setblock {n+1} 66 {z+1} therma_probe:drain"]
    elif stage.startswith("cryo"):
        nets = int(stage.replace("cryo", ""))
        c += row_force(10, 14)  # temporary: keep build commands in loaded area while rows are added
        for i in range(nets):
            z = 30 + i * 12
            c += row_force(z - 2, z + 2)
            c += [f"setblock -1 66 {z} therma_probe:fountain",
                  f"fill 0 66 {z} 299 66 {z} thermaducts:energy_duct_superconductor",
                  f"setblock 300 66 {z} therma_probe:drain"]
    else:
        raise SystemExit("unknown stage " + stage)
    return c

def clean_cmds():
    # the "remove whole area" forceload remove hangs the server (huge WB sync); use row strips.
    out = []
    for z in range(14, 230, 2):
        out.append(f"forceload remove -32 {z} 340 {z + 1}")
    for z in range(392, 940, 2):
        out.append(f"forceload remove -32 {z} 340 {z + 1}")
    return out

if __name__ == "__main__":
    stage = sys.argv[1]
    if stage == "clean":
        send_all(clean_cmds())
        print("cleaned forceload")
    else:
        out = send_all(stage_cmds(stage))
        print(f"built {stage}, responses: {len(out)}")
        for o in out[-8:]:
            print(" >", o[:140].replace("\n", " "))
