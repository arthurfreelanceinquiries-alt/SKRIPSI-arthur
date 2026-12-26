#!/usr/bin/env python3
"""Reproducible exploratory measurement audit: parallel analysis + PAF/Promax.

Maps 27 Likert item codes from column headers, retains complete cases, and
writes aggregate diagnostics only. It never modifies respondent-level data.
"""
from __future__ import annotations
import argparse, hashlib, json, re
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats
from scipy.optimize import linear_sum_assignment

CONSTRUCTS={"Y":[f"Y{i}" for i in range(1,7)],
 "X1":[f"X1_{i}" for i in range(1,6)],
 "X2":[f"X2_{i}" for i in range(1,6)],
 "X3":[f"X3_{i}" for i in range(1,6)],
 "M":[f"M{i}" for i in range(1,7)]}
ITEMS=[v for g in CONSTRUCTS.values() for v in g]
ITEM_RE=re.compile(r"^\s*(Y[1-6]|X[123]_[1-5]|M[1-6])\s*\.",re.I)

def _read_xlsx_stdlib(path: Path, sheet_name: str):
    import zipfile, xml.etree.ElementTree as ET
    ns_main = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
    ns = {"s": ns_main}
    with zipfile.ZipFile(path) as z:
        ss = []
        if "xl/sharedStrings.xml" in z.namelist():
            for si in ET.fromstring(z.read("xl/sharedStrings.xml")).findall("s:si", ns):
                ss.append("".join(t.text or "" for t in si.iter(f"{{{ns_main}}}t")))
        target_xml = "xl/worksheets/sheet1.xml"
        if sheet_name and "xl/workbook.xml" in z.namelist() and "xl/_rels/workbook.xml.rels" in z.namelist():
            wb = ET.fromstring(z.read("xl/workbook.xml"))
            rels = ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))
            rid_map = {r.attrib.get("Id"): r.attrib.get("Target") for r in rels}
            for sh in wb.findall(".//s:sheet", ns):
                if sh.attrib.get("name") == sheet_name:
                    rid = sh.attrib.get("{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id")
                    if rid in rid_map:
                        tgt = rid_map[rid].lstrip("/")
                        target_xml = tgt if tgt.startswith("xl/") else f"xl/{tgt}"
                    break
        sheet = ET.fromstring(z.read(target_xml))
        def _col_idx(col_letters: str) -> int:
            n = 0
            for ch in col_letters:
                n = n * 26 + (ord(ch) - ord("A") + 1)
            return n - 1
        raw_rows, max_col = [], 0
        for row in sheet.findall(".//s:sheetData/s:row", ns):
            rm = {}
            for c in row.findall("s:c", ns):
                ref = c.attrib.get("r", "")
                cs = "".join(ch for ch in ref if ch.isalpha())
                if not cs: continue
                idx = _col_idx(cs); max_col = max(max_col, idx + 1)
                t = c.attrib.get("t"); v = c.find("s:v", ns)
                val = v.text if v is not None else ""
                if t == "s" and val != "": val = ss[int(val)]
                rm[idx] = val
            if rm: raw_rows.append(rm)
    if not raw_rows: return pd.DataFrame()
    headers = [str(raw_rows[0].get(i, f"col_{i}")).strip() for i in range(max_col)]
    return pd.DataFrame([[r.get(i, np.nan) for i in range(max_col)] for r in raw_rows[1:]], columns=headers)

def read_input(path,sheet):
    if path.suffix.lower()==".csv": return pd.read_csv(path)
    if path.suffix.lower() in {".xlsx",".xlsm",".xls"}:
        try:
            return pd.read_excel(path,sheet_name=sheet)
        except ImportError:
            return _read_xlsx_stdlib(path,sheet)
    raise ValueError("Input must be XLSX/XLSM/XLS/CSV")

def item_matrix(df):
    mapped={}
    for col in df.columns:
        m=ITEM_RE.match(str(col))
        if m:
            key=m.group(1).upper()
            if key in mapped: raise ValueError(f"Duplicate item header: {key}")
            mapped[key]=pd.to_numeric(df[col],errors="coerce")
    missing=[x for x in ITEMS if x not in mapped]
    if missing: raise ValueError(f"Missing item headers: {missing}")
    x=pd.DataFrame({k:mapped[k] for k in ITEMS})
    return x.where(x.isin([1,2,3,4,5]))

def kmo_bartlett(R,n):
    inv=np.linalg.pinv(R); d=np.sqrt(np.outer(np.diag(inv),np.diag(inv)))
    partial=np.where(d>0,-inv/d,0.0); np.fill_diagonal(partial,0)
    r=R.copy(); np.fill_diagonal(r,0)
    kmo=(r*r).sum()/((r*r).sum()+(partial*partial).sum())
    sign,ld=np.linalg.slogdet(R); p=R.shape[0]
    chi=-(n-1-(2*p+5)/6)*ld if sign>0 else float("nan")
    df=p*(p-1)//2
    return {"kmo":float(kmo),"bartlett_chi2":float(chi),"bartlett_df":int(df),
            "bartlett_p":float(stats.chi2.sf(chi,df))}

def varimax(L):
    p,k=L.shape; h=np.sqrt((L*L).sum(axis=1,keepdims=True)); h[h==0]=1
    A=L/h; T=np.eye(k); old=0.0
    for _ in range(500):
        Z=A@T
        u,s,vt=np.linalg.svd(A.T@(Z**3-(1/p)*Z@np.diag(np.diag(Z.T@Z))))
        T=u@vt; cur=float(s.sum())
        if old and abs(cur-old)/max(cur,1e-15)<1e-7: break
        old=cur
    return (A@T)*h

def promax(L,power=4):
    target=np.sign(L)*np.abs(L)**power
    T=np.linalg.solve(L.T@L,L.T@target)
    phi=np.linalg.inv(T.T@T); scale=np.sqrt(np.diag(phi))
    return L@T@np.diag(scale),phi/np.outer(scale,scale)

def paf(R,k):
    inv=np.linalg.pinv(R); h=np.clip(1-1/np.diag(inv),0,.99)
    for it in range(1,1001):
        red=R.copy(); np.fill_diagonal(red,h)
        ev,V=np.linalg.eigh(red); ix=np.argsort(ev)[::-1]
        ev,V=ev[ix],V[:,ix]
        L=V[:,:k]*np.sqrt(np.maximum(ev[:k],0))
        hn=np.clip((L*L).sum(axis=1),0,.999)
        delta=float(np.max(np.abs(hn-h))); h=hn
        if delta<1e-7: return L,h,it,delta
    raise RuntimeError("PAF failed to converge")

def paf_promax(R,k):
    L,h,it,delta=paf(R,k); P,Phi=promax(varimax(L))
    aff=np.array([np.abs(P[[ITEMS.index(x) for x in CONSTRUCTS[c]],:]).mean(0)
                  for c in CONSTRUCTS])
    if k>=len(CONSTRUCTS):
        rr,cc=linear_sum_assignment(-aff)
        assign={list(CONSTRUCTS)[i]:int(j) for i,j in zip(rr,cc)}
    else:
        assign={c:int(np.argmax(aff[i])) for i,c in enumerate(CONSTRUCTS)}
    signs=np.ones(k)
    for c,j in assign.items():
        ids=[ITEMS.index(x) for x in CONSTRUCTS[c]]
        signs[j]=1 if P[ids,j].mean()>=0 else -1
    P=P@np.diag(signs); Phi=np.diag(signs)@Phi@np.diag(signs)
    summary={}; loading_rows=[]; correlations={}
    for c,items in CONSTRUCTS.items():
        j=assign[c]; ids=[ITEMS.index(x) for x in items]
        primary=P[ids,j]
        cross=np.max(np.abs(np.delete(P[ids,:],j,axis=1)),axis=1)
        summary[c]={"factor":j+1,"primary_min":float(primary.min()),
                    "primary_max":float(primary.max()),"max_cross":float(cross.max())}
        for item,pr,cr,idx in zip(items,primary,cross,ids):
            row={"item":item,"construct":c,"primary":float(pr),"max_cross":float(cr)}
            for c2,j2 in assign.items(): row[c2]=float(P[idx,j2])
            loading_rows.append(row)
    for c,j in assign.items(): correlations[c]={c2:float(Phi[j,j2]) for c2,j2 in assign.items()}
    return {"iterations":it,"convergence_delta":delta,
            "communality_min":float(h.min()),"communality_max":float(h.max()),
            "mean_communality":float(h.mean()),"assignment":assign,
            "summary":summary,"factor_correlations":correlations,
            "pattern_loadings":loading_rows,
            "affinity":{c:{str(i+1):float(aff[j,i]) for i in range(k)}
                        for j,c in enumerate(CONSTRUCTS)}}

def parallel_analysis(X,obs,reps,seed):
    rng=np.random.default_rng(seed); n,p=X.shape
    simulations=np.empty((reps,p))
    for b in range(reps):
        xp=np.column_stack([rng.permutation(X[:,j]) for j in range(p)])
        z=(xp-xp.mean(0))/xp.std(0,ddof=1)
        simulations[b]=np.linalg.eigvalsh(np.corrcoef(z,rowvar=False))[::-1]
    p95=np.quantile(simulations,.95,axis=0); retain=obs>p95
    return {"repetitions":reps,"seed":seed,"percentile":95,
            "random_eigenvalues_p95":p95.tolist(),"retain_by_rank":retain.tolist(),
            "suggested_factors":int(retain.sum())}

def main():
    p=argparse.ArgumentParser(description="PAF-Promax and parallel analysis")
    p.add_argument("--input",required=True,type=Path)
    p.add_argument("--sheet",default="Form Responses 1")
    p.add_argument("--expected-n",type=int,default=333)
    p.add_argument("--reps",type=int,default=2000)
    p.add_argument("--seed",type=int,default=20261226)
    p.add_argument("--out",type=Path,default=Path("measurement_structure_results.json"))
    a=p.parse_args()
    if a.reps<100: raise ValueError("--reps must be at least 100; use 2000 for final")
    digest=hashlib.sha256(a.input.read_bytes()).hexdigest()
    raw=read_input(a.input,a.sheet); all_items=item_matrix(raw)
    x=all_items.loc[all_items.notna().all(axis=1)]
    if a.expected_n and len(x)!=a.expected_n:
        raise ValueError(f"Complete N={len(x)}; expected {a.expected_n}. Check sample and header mapping.")
    X=x.to_numpy(float); Z=(X-X.mean(0))/X.std(0,ddof=1); R=np.corrcoef(Z,rowvar=False)
    eig=np.linalg.eigvalsh(R)[::-1]
    result={"input_sha256":digest,"raw_rows":len(raw),"complete_n":len(X),
      "n_items":len(ITEMS),"items":ITEMS,"kmo_bartlett":kmo_bartlett(R,len(X)),
      "pca_eigenvalues":eig.tolist(),
      "parallel_analysis":parallel_analysis(X,eig,a.reps,a.seed),
      "paf_promax_5factor":paf_promax(R,5),
      "paf_promax_4factor":paf_promax(R,4),
      "warning":"Exploratory only; do not interpret as CFA, AVE, or confirmatory validity."}
    a.out.parent.mkdir(parents=True,exist_ok=True)
    a.out.write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding="utf-8")
    print(json.dumps({"N":len(X),"KMO":result["kmo_bartlett"]["kmo"],
      "parallel_factors":result["parallel_analysis"]["suggested_factors"],
      "output":str(a.out)},ensure_ascii=False))
if __name__=="__main__": main()
