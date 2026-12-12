# Created and owned by Shoukhin.
import json,re,math
from pathlib import Path
def ident(x):
    if not isinstance(x,str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,63}",x):raise ValueError("invalid identifier")
    return x
def num(x,lo=0,hi=2**64-1):
    if isinstance(x,str) and re.fullmatch(r"[0-9]{1,20}",x):x=int(x)
    if type(x) is not int or not lo<=x<=hi:raise ValueError("invalid integer")
    return x
def text(x,limit=2000):
    if not isinstance(x,str) or not x.strip() or len(x)>limit or "\x00" in x:raise ValueError("invalid text")
    return x
def rows(x,limit=1000):
    if not isinstance(x,list) or len(x)>limit:raise ValueError("invalid list")
    return x
import ipaddress,subprocess
def net(s):return ipaddress.ip_network(s,strict=True)
def run(d):
    actual=[]
    for x in rows(d["routes"],2000):
        actual.append((net(x["prefix"]),ident(x["interface"]),str(x["table"]),num(x["metric"],0,2**31-1)))
    issues=[]
    for e in rows(d["expected"],256):
        owner=ident(e["owner"]);p=net(e["prefix"]);dev=ident(e["interface"])
        if not any(r==p and i==dev for r,i,t,m in actual):issues.append({"owner":owner,"kind":"expected_route_missing","prefix":str(p)})
        for r,i,t,m in actual:
            if r.version==p.version and i!=dev and r.subnet_of(p):
                issues.append({"owner":owner,"kind":"competing_prefix" if r==p else "more_specific_candidate","prefix":str(r),"interface":i,"table":t,"metric":m})
    return {"issues":issues,"route_count":len(actual)}
def collect(exe):
    p=Path(exe).resolve(strict=True)
    if p.name!="ip" or not p.is_file():raise ValueError("trusted iproute2 executable required")
    out=[]
    for version in (4,6):
        r=subprocess.run([str(p),"-j","-"+str(version),"route","show","table","all"],capture_output=True,check=True,timeout=10)
        if len(r.stdout)>2097152:raise ValueError("route inventory limit")
        for x in rows(json.loads(r.stdout),2000):
            if not x.get("dev") or x.get("type") in ("local","broadcast"):continue
            dst=x.get("dst","default");dst=("0.0.0.0/0" if version==4 else "::/0") if dst=="default" else dst
            out.append({"prefix":str(ipaddress.ip_network(dst,strict=False)),"interface":x["dev"],"table":str(x.get("table","main")),"metric":x.get("metric",0)})
    return out
