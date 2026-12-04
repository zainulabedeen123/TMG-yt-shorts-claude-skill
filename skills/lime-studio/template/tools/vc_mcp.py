import json, subprocess, sys
class VC:
    def __init__(self):
        self.p = subprocess.Popen(["/Applications/VibezCut.app/Contents/MacOS/vibezcut-cli", "mcp"], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True)
        self.i = 0
        self.rpc("initialize", {"protocolVersion": "2025-06-18", "capabilities": {}, "clientInfo": {"name": "cli", "version": "1"}})
        self.p.stdin.write(json.dumps({"jsonrpc": "2.0", "method": "notifications/initialized"}) + "\n"); self.p.stdin.flush()
    def rpc(self, m, params):
        self.i += 1
        self.p.stdin.write(json.dumps({"jsonrpc": "2.0", "id": self.i, "method": m, "params": params}) + "\n"); self.p.stdin.flush()
        while True:
            r = json.loads(self.p.stdout.readline())
            if r.get("id") == self.i: return r
    def call(self, name, args):
        r = self.rpc("tools/call", {"name": name, "arguments": args})
        if "error" in r: raise RuntimeError(r["error"])
        c = r["result"].get("content", [])
        txt = "\n".join(x.get("text", "") for x in c)
        if r["result"].get("isError"): raise RuntimeError(txt)
        try: return json.loads(txt)
        except Exception: return txt
if __name__ == "__main__":
    v = VC(); t = v.rpc("tools/list", {})["result"]["tools"]
    for x in t: print(x["name"], "-", x.get("description", "")[:150].replace("\n", " "))
