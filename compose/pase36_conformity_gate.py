"""Pase 36 — conformity gate for connected-device software.
Decides, per market, the ROUTE (self-declaration vs third-party) and the ARTIFACT owed.
Region vocabulary is CLOSED: North America | EMEA | APAC | LATAM | Global.
"""
REGIONS = {"North America", "EMEA", "APAC", "LATAM", "Global"}

# Secondary-sourced parameters (G36-1: no primary source reachable). Versioned by authority.
MARKETS = {
  "EU":   {"region":"EMEA","regime":"RED DA (EU) 2022/30 + EN 18031","mandatory":True,
           "self_declare":True,"restriction_sensitive":True,"third_party_body":"notified body",
           "artifact":"EU declaration of conformity + technical documentation","since":"2025-08-01"},
  "UK":   {"region":"EMEA","regime":"PSTI Act + Schedule 1","mandatory":True,
           "self_declare":True,"restriction_sensitive":False,"third_party_body":None,
           "artifact":"statement of compliance (retain 10 y)","since":"2024-04-29"},
  "US":   {"region":"North America","regime":"FCC Cyber Trust Mark","mandatory":False,
           "self_declare":False,"restriction_sensitive":False,"third_party_body":"CyberLAB / lead administrator",
           "artifact":None,"since":None},   # not operational: no product may bear the mark yet
  "SG":   {"region":"APAC","regime":"CLS","mandatory":"routers_only",
           "self_declare":True,"restriction_sensitive":False,"third_party_body":"approved test lab (L3/L4)",
           "artifact":"CLS label level 1-4","since":"2020-10-01"},
  "JP":   {"region":"APAC","regime":"JC-STAR","mandatory":False,
           "self_declare":True,"restriction_sensitive":False,"third_party_body":"IPA (STAR-3/4)",
           "artifact":"JC-STAR star level","since":"2025-03-25"},
  "BR":   {"region":"LATAM","regime":"Anatel Act 77/2021 + Act 16417/2024 audit","mandatory":True,
           "self_declare":False,"restriction_sensitive":False,"third_party_body":"Anatel-designated certification body (in-country lab)",
           "artifact":"homologation + cybersecurity audit report","since":"2025-11-26"},
  "MX":   {"region":"LATAM","regime":None,"mandatory":False,"self_declare":None,
           "restriction_sensitive":False,"third_party_body":None,"artifact":None,"since":None},
}

def route(market, *, internet_connected=True, is_router=False, restriction_triggered=False):
    m = MARKETS.get(market)
    if m is None: raise KeyError(f"unknown market {market!r}")
    if m["region"] not in REGIONS: raise ValueError(f"region {m['region']!r} outside closed vocabulary")
    if m["regime"] is None: return {"duty":False,"route":None,"artifact":None,"why":"no regime measured"}
    if not internet_connected and market=="EU":
        return {"duty":False,"route":None,"artifact":None,"why":"RED DA art.3(3)(d) needs internet-connected radio equipment"}
    if market=="US":
        return {"duty":False,"route":"voluntary","artifact":None,
                "why":"program not operational: administrators not yet authorised to approve label use"}
    mand = m["mandatory"]
    if mand=="routers_only":
        duty = bool(is_router)
    else:
        duty = bool(mand)
    if m["restriction_sensitive"] and restriction_triggered:
        return {"duty":duty,"route":"third_party","artifact":m["artifact"],
                "body":m["third_party_body"],"why":"restriction triggered: Annex II presumption lost"}
    if not m["self_declare"]:
        return {"duty":duty,"route":"third_party","artifact":m["artifact"],
                "body":m["third_party_body"],"why":"regime has no self-declaration route"}
    return {"duty":duty,"route":"self_declare","artifact":m["artifact"],"why":"standard applied in full"}

def strictness(market):
    m=MARKETS[market]
    if m["regime"] is None: return 0
    if market=="US": return 1
    if not m["self_declare"]: return 4
    if m["mandatory"] is True: return 3
    return 2
