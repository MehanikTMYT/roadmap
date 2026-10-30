#!/usr/bin/env python3
"""DynaDucts quick-bench builder & runner on FI (namespace dynamiducts). Stages: item100, fluid100, energy100, servo sanity, cryo12."""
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
    s.sendall(pkt(1, 3, PASS)); read_pkt(s)
    out = []
    for c in cmds:
        s.sendall(pkt(2, 2, c))
        out.append(read_pkt(s)[2])
    s.close()
    return out

def row_force(zmin, zmax):
    c = []
    z = zmin
    while z <= zmax:
        c.append(f"forceload add -32 {z} 340 {min(z + 1, zmax)}")
        z += 2
    return c

def stage(stage):
    c = []
    zbase = 2000
    if stage == "item100":
        z = zbase
        c += row_force(z - 4, z + 6)
        c += [f"fill -6 64 {z-4} 400 72 {z+6} minecraft:air",
              f"setblock -3 66 {z} minecraft:chest",
              f"setblock -2 66 {z} dynamiducts:item_duct_basic",
              f"fill -1 66 {z} 100 66 {z} dynamiducts:item_duct_basic",
              f"setblock 101 66 {z} dynamiducts:item_duct_basic",
              f"setblock 102 66 {z} minecraft:barrel",
              f"data merge block -2 66 {z} {{Connections:[B;0b,0b,0b,0b,0b,0b],Attachments:[{{}},{{}},{{}},{{}},{{Id:\"dynamiducts:servo_item\",TierIndex:4,RedstoneMode:0,IsPowered:true}},{{}}]}}"]
        slots = ",".join([f"{{Slot:{s}b,id:\"minecraft:stick\",count:512}}" for s in range(27)])
        c += [f"data merge block -3 66 {z} {{Items:[{slots}]}}"]
    elif stage == "fluid100":
        z = zbase + 10
        c += row_force(z - 4, z + 6)
        c += [f"fill -6 64 {z-4} 400 72 {z+6} minecraft:air",
              f"setblock -1 66 {z} therma_probe:fluid_fountain",
              f"fill 0 66 {z} 100 66 {z} dynamiducts:fluid_duct_basic",
              f"setblock 101 66 {z} therma_probe:fluid_drain",
              f"data merge block -1 66 {z} {{Push:1b}}"]
    elif stage == "energy100":
        z = zbase + 20
        c += row_force(z - 4, z + 6)
        c += [f"fill -6 64 {z-4} 400 72 {z+6} minecraft:air",
              f"setblock -1 66 {z} therma_probe:fountain",
              f"fill 0 66 {z} 100 66 {z} dynamiducts:energy_duct_basic",
              f"setblock 101 66 {z} therma_probe:drain",
              f"setblock 101 66 {z+1} therma_probe:drain"]
    elif stage == "servo":
        z = zbase + 30
        c += row_force(z - 2, z + 2)
        c += [f"fill -6 64 {z-2} 40 72 {z+2} minecraft:air",
              f"setblock -3 66 {z} minecraft:chest",
              f"setblock -2 66 {z} dynamiducts:item_duct_basic",
              f"setblock -1 66 {z} dynamiducts:item_duct_basic",
              f"setblock 0 66 {z} minecraft:barrel",
              f"data merge block -2 66 {z} {{Connections:[B;0b,0b,0b,0b,0b,0b],Attachments:[{{}},{{}},{{}},{{}},{{Id:\"dynamiducts:servo_item\",TierIndex:4,RedstoneMode:0,IsPowered:true}},{{}}]}}",
              f"data merge block -3 66 {z} {{Items:[{{Slot:0b,id:\"minecraft:stick\",count:64}}]}}"]
    elif stage.startswith("cryo"):
        nets = int(stage.replace("cryo", ""))
        for i in range(nets):
            z = 2100 + i * 12
            c += row_force(z - 2, z + 2)
            c += [f"setblock -1 66 {z} therma_probe:fountain",
                  f"fill 0 66 {z} 299 66 {z} dynamiducts:energy_duct_superconductor",
                  f"setblock 300 66 {z} therma_probe:drain"]
    else:
        raise SystemExit("unknown stage " + stage)
    return c

if __name__ == "__main__":
    for st in sys.argv[1:]:
        out = send_all(stage(st))
        print(f"built {st}: {len(out)} resp")
        for o in out[-3:]:
            print(" >", o[:100])
