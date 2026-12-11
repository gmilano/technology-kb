import sys
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import pase36_conformity_gate as g
P=F=0
def ck(label,cond):
    global P,F
    if cond: P+=1
    else: F+=1; print("  FAIL:",label)
# --- route assertions
ck("EU mandatory",            g.route("EU")["duty"] is True)
ck("EU self-declare default", g.route("EU")["route"]=="self_declare")
ck("EU restriction->3rd pty", g.route("EU",restriction_triggered=True)["route"]=="third_party")
ck("EU restriction body",     g.route("EU",restriction_triggered=True)["body"]=="notified body")
ck("EU non-connected no duty",g.route("EU",internet_connected=False)["duty"] is False)
ck("UK mandatory",            g.route("UK")["duty"] is True)
ck("UK self-declare",         g.route("UK")["route"]=="self_declare")
ck("UK artifact 10y",         "10 y" in g.route("UK")["artifact"])
ck("UK no restriction path",  g.route("UK",restriction_triggered=True)["route"]=="self_declare")
ck("US no duty",              g.route("US")["duty"] is False)
ck("US voluntary route",      g.route("US")["route"]=="voluntary")
ck("US no artifact",          g.route("US")["artifact"] is None)
ck("SG router duty",          g.route("SG",is_router=True)["duty"] is True)
ck("SG non-router no duty",   g.route("SG",is_router=False)["duty"] is False)
ck("JP voluntary no duty",    g.route("JP")["duty"] is False)
ck("JP self-declare avail",   g.route("JP")["route"]=="self_declare")
ck("BR mandatory",            g.route("BR")["duty"] is True)
ck("BR third party only",     g.route("BR")["route"]=="third_party")
ck("BR in-country lab",       "in-country" in g.route("BR")["body"])
ck("MX no regime",            g.route("MX")["duty"] is False)
# --- the headline ordering, asserted
ck("BR strictest",            g.strictness("BR")==4)
ck("ordering BR>EU>JP>US",    g.strictness("BR")>g.strictness("EU")>g.strictness("JP")>g.strictness("US"))
ck("US above MX only",        g.strictness("US")>g.strictness("MX"))
# --- closed vocabulary
ck("all regions in vocab",    all(m["region"] in g.REGIONS for m in g.MARKETS.values()))
ck("no Latam drift",          "Latam" not in g.REGIONS and "Europe" not in g.REGIONS and "Brazil" not in g.REGIONS)
print(f"\nPASS={P} FAIL={F}")

print("\n=== NEGATIVE CONTROLS (each MUST fail with its own diagnosis) ===")
def mustfail(label,fn,expect):
    try:
        fn(); print(f"  !! NO-FAIL: {label}  <-- control broken")
    except Exception as e:
        ok = expect in str(e) or expect in type(e).__name__
        print(f"  {'ok' if ok else '!! WRONG DIAG'}: {label} -> {type(e).__name__}: {e}")
mustfail("unknown market",      lambda: g.route("ZZ"), "unknown market")
def drift():
    g.MARKETS["XX"]={"region":"Latam","regime":"x","mandatory":True,"self_declare":True,
                     "restriction_sensitive":False,"third_party_body":None,"artifact":"a","since":None}
    try: g.route("XX")
    finally: del g.MARKETS["XX"]
mustfail("region drift 'Latam'",drift,"outside closed vocabulary")
def drift2():
    g.MARKETS["YY"]={"region":"Brazil","regime":"x","mandatory":True,"self_declare":True,
                     "restriction_sensitive":False,"third_party_body":None,"artifact":"a","since":None}
    try: g.route("YY")
    finally: del g.MARKETS["YY"]
mustfail("region drift 'Brazil'",drift2,"outside closed vocabulary")
mustfail("missing market key",  lambda: g.route(None), "unknown market")
def badorder():
    assert g.strictness("US")>g.strictness("BR"), "US is not stricter than BR"
mustfail("false ordering claim",badorder,"US is not stricter")
def usartifact():
    r=g.route("US"); assert r["artifact"] is not None, "US has no artifact to ship"
mustfail("US artifact claim",   usartifact,"no artifact")
sys.exit(1 if F else 0)
