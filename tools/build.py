#!/usr/bin/env python3
"""Builds custom_components/adwaita/themes/*.yaml from Flamingo's palettes.  Usage: build.py path/to/flamingo"""
import json,re,sys,os,pathlib
R=sys.argv[1]; HERE=pathlib.Path(__file__).parent
src=open(R+"/tools/theme.py").read()
grab=lambda n:re.search(r'^def %s\(.*?(?=^\S)'%n,src,re.S|re.M).group(0)
E=json.load(open(R+"/themes/accents.json")); ns={"extra":lambda:E,"json":json,"os":os}
exec("".join(re.search(r'^%s = .*?(?=^\S)'%n,src,re.S|re.M).group(0) for n in ("GNOME_HEX","FALLBACK","MAX_ACCENTS"))+"".join(grab(n) for n in ("contrast","palette_accents","hls","pick_accent","hex_rgb","rgb_hex","mix","lum","on_color","full")),ns)
mix,rgb,hexs,con,on=(ns[k] for k in("mix","hex_rgb","rgb_hex","contrast","on_color"))
def solid(v,bg):
    v=v.strip()
    if v.startswith("#"): return ("#"+"".join(c*2 for c in v[1:]) if len(v)==4 else v[:7]).lower()
    p=[float(x) for x in re.split(r'[ ,/]+',v[v.index("(")+1:-1].strip())]; a=p[3] if len(p)>3 else 1
    b=rgb(bg); return hexs([b[i]+(p[i]-b[i])*a for i in range(3)])
def rgba(h,a): return "rgba(%d, %d, %d, %s)"%(*rgb(h),a)
GN=ns["GNOME_HEX"]
def mode(bg,fg,header,hfg,side,sfg,card,cfg,dialog,acc,afg,hues,dark,tog,togfg,hline,sline,link,st,view):
    a=.64
    while a<1 and min(con(mix(s,fg,a),s) for s in (bg,card,side))<4.5: a+=.02
    dim=mix(bg,fg,min(a,1)); shade=.36 if dark else .12
    V={}; P="var(--primary-color)"; FG="var(--text-primary-color)"; HOV="color-mix(in srgb, var(--primary-color) 90%, var(--text-primary-color))"
    V.update({"adw-accent":acc,"adw-accent-fg":afg,
     "primary-text-color":fg,"secondary-text-color":dim,"disabled-text-color":mix(bg,fg,.45),
     "ha-color-text-primary":fg,"ha-color-text-secondary":dim,"ha-color-text-link":link,
     "primary-background-color":bg,"lovelace-background":bg,"secondary-background-color":mix(bg,fg,.08),"clear-background-color":view,
     "card-background-color":card,"ha-card-background":card,"mdc-theme-surface":dialog,"ha-dialog-surface-background":dialog,
     "ha-color-surface-default":dialog,"ha-color-on-surface-default":fg,
     "app-header-background-color":header,"app-header-text-color":hfg,"app-header-edit-background-color":mix(header,hfg,.12),"app-header-edit-text-color":hfg,
     "app-header-border-bottom":"1px solid "+hline,"adw-header-line":hline,"adw-header-bg":header,
     "sidebar-background-color":side,"sidebar-text-color":sfg,"sidebar-icon-color":sfg,"sidebar-selected-icon-color":sfg,"sidebar-selected-text-color":sfg,"adw-sidebar-line":sline,
     "divider-color":rgba(fg,.12),"outline-color":rgba(fg,.15),"outline-hover-color":rgba(fg,.25),"adw-row-line":rgba("#000006",.36) if dark and tog.startswith("rgba") else rgba(fg,.1),
     "scrollbar-thumb-color":rgba(fg,.3),"adw-media":st["cover"],"adw-toggle-bg":tog,"adw-toggle-fg":togfg,"adw-knob":"#d2d2d2" if dark else "#ffffff"})
    form=rgba(fg,.1)
    V.update({"ha-color-form-background":mix(card,fg,.08),"ha-color-form-background-hover":mix(card,fg,.13),"ha-color-form-background-disabled":mix(card,fg,.04),"input-fill-color":mix(card,fg,.08),
     "ha-color-focus":"color-mix(in srgb, var(--primary-color) 50%, transparent)","wa-focus-ring-color":"color-mix(in srgb, var(--primary-color) 50%, transparent)",
     "ha-color-fill-primary-loud-resting":P,"ha-color-fill-primary-loud-hover":HOV,"ha-color-fill-primary-loud-active":"color-mix(in srgb, var(--primary-color) 80%, #000006)","ha-color-on-primary-loud":FG,
     "ha-color-fill-primary-normal-resting":rgba(fg,.1),"ha-color-fill-primary-normal-hover":rgba(fg,.15),"ha-color-fill-primary-normal-active":rgba(fg,.3),"ha-color-on-primary-normal":fg,
     "ha-color-fill-primary-quiet-resting":rgba(fg,.07),"ha-color-fill-primary-quiet-hover":rgba(fg,.07),"ha-color-fill-primary-quiet-active":rgba(fg,.16),"ha-color-on-primary-quiet":link,
     "ha-color-fill-neutral-normal-resting":rgba(fg,.1),"ha-color-fill-neutral-normal-hover":rgba(fg,.15),"ha-color-fill-neutral-normal-active":rgba(fg,.3),"ha-color-on-neutral-normal":fg,
     "ha-color-fill-neutral-quiet-resting":rgba(fg,.05),"ha-color-fill-neutral-quiet-hover":rgba(fg,.07),"ha-color-fill-neutral-quiet-active":rgba(fg,.16),"ha-color-on-neutral-quiet":fg,
     "ha-switch-background-color":rgba(fg,.15),"ha-switch-background-color-hover":rgba(fg,.2),"ha-switch-border-color":"transparent",
     "ha-switch-checked-background-color":P,"ha-switch-checked-background-color-hover":HOV,"ha-switch-checked-border-color":"transparent",
     "ha-switch-thumb-background-color":"#d2d2d2" if dark else "#ffffff","ha-switch-thumb-background-color-hover":"#ffffff","ha-switch-thumb-border-color":"transparent","ha-switch-thumb-border-color-hover":"transparent",
     "ha-switch-checked-thumb-background-color":FG,"ha-switch-checked-thumb-background-color-hover":FG,"ha-switch-checked-thumb-border-color":"transparent"})
    for n in ("red","pink","purple","blue","teal","green","yellow","orange"): V[n+"-color"]=hues[n]
    V.update({"amber-color":st["light"],"deep-orange-color":st["heat"],"cyan-color":hues["teal"],"light-blue-color":hues["blue"],"indigo-color":hues["blue"],"light-green-color":hues["green"],"deep-purple-color":hues["purple"],
     "error-color":hues["red"],"warning-color":hues["orange"],"success-color":hues["green"],"info-color":hues["blue"],
     "state-inactive-color":dim,"state-icon-color":fg,"state-cover-active-color":st["cover"],"state-lock-locked-color":st["safe"],"state-light-active-color":st["light"],"state-climate-heat-color":st["heat"],
     **{"state-%s-color"%k:"var(--primary-color)" for k in("switch-active","input_boolean-active","media_player-active","fan-active","climate-cool","active","vacuum-active","humidifier-on")}})
    # charts: the theme's accent first, then its other colors, none twice
    graph=list(dict.fromkeys([acc,*(hues[n] for n in ("blue","orange","green","purple","red","teal","yellow","pink"))]))
    apart=[]
    for c in graph:
        if all(sum((x-y)**2 for x,y in zip(rgb(c),rgb(o)))>1600 for o in apart): apart.append(c)
    V.update({f"graph-color-{i+1}":c for i,c in enumerate(apart)})
    sh=.2 if dark else .07
    V["ha-card-box-shadow"]="0 0 0 1px rgba(0,0,6,.03), 0 1px 3px 1px rgba(0,0,6,.07), 0 2px 6px 2px rgba(0,0,6,.03)"
    return V
ROLE=("safe",)
def adw(dark):
    h=dict(GN); h.update({"red":"#e01b24" if not dark else "#ed333b"})
    st={"light":"#f5c211","heat":"#e66100","safe":"#26a269","cover":"#9141ac"}
    return mode("#222226","#ffffff","#2e2e32","#ffffff","#2e2e32","#ffffff","#343437","#ffffff","#36363a","#3584e4","#ffffff",h,1,"rgba(255, 255, 255, 0.2)","#ffffff","rgba(0, 0, 6, 0.36)","rgba(0, 0, 6, 0.36)","oklab(from var(--primary-color) max(l, 0.85) a b)",st,"#1d1d20") if dark else \
     mode("#fafafb","#323233","#ffffff","#323233","#ebebed","#323233","#ffffff","#323233","#fafafb","#3584e4","#ffffff",h,0,"#ffffff","#323233","rgba(0, 0, 6, 0.12)","rgba(0, 0, 6, 0.07)","oklab(from var(--primary-color) min(l, 0.5) a b)",st,"#ffffff")
T={}
for fam in ("yaru","rewaita","everblush","zorin"):
    for t in json.load(open(f"{R}/themes/{fam}.json"))["themes"]: T[t["id"]]=dict(t,family=fam)
def pal(id):
    t=T[id]; c=ns["full"](t["colors"]); bg=solid(c["window-bg-color"],"#000000")
    c={k:solid(v,bg) for k,v in c.items() if isinstance(v,str) and re.match(r'#|rgba?\(',v.strip())}
    d=t["dark"]; fg=c["window-fg-color"]
    if t["family"]=="zorin":
        acc,afg=c["accent"],c["accent-fg"]; h=dict(GN); h.update(red=c["red-1"],green=c["green-1"],yellow=c["yellow-1"],orange=c["yellow-1"])
        st={"light":c["yellow-1"],"heat":c["yellow-1"],"safe":c["green-1"],"cover":acc}
    else:
        A=ns["palette_accents"](t,c); P=lambda w:A[ns["pick_accent"](A,w)][1].lower(); y=t["family"]=="yaru"
        acc=P("orange" if y else "blue"); afg="#ffffff" if y else on(acc); h={n:P(n) for n in GN}
        st={"light":h["yellow"],"heat":h["orange"],"safe":h["green"],"cover":h["purple"]}
    return mode(bg,fg,c["headerbar-bg-color"],c["headerbar-fg-color"],c["sidebar-bg-color"],c["sidebar-fg-color"],c.get("card-bg-color",bg),c["card-fg-color"],c["dialog-bg-color"],acc,afg,h,d,
      c.get("active-toggle-bg-color","rgba(255, 255, 255, 0.2)" if d else "#ffffff"),c.get("active-toggle-fg-color",fg),"rgba(0, 0, 6, 0.36)" if d else "rgba(0, 0, 6, 0.12)",c["sidebar-border-color"],"var(--primary-color)",st,c["view-bg-color"])
# ---- entries: a dark palette with its light partner, as Flamingo pairs them
pairs=dict(E["pairs"]); entries=[]; used=set()
strip=lambda n:re.sub(r' (Dark|Light)$','',n)
for id,t in T.items():
    if not t["dark"]: continue
    l=pairs.get(id); l=l if l in T else None; used|={id,l}
    entries.append((strip(t["name"]) if t["family"] in ("yaru","zorin") else t["name"],id,l))
for id,t in T.items():
    if not t["dark"] and id not in used: entries.append((t["name"]+(" Light" if "Light" not in t["name"] and any(e[0]==t["name"] for e in entries) else ""),E["pairs_back"].get(id) if id=="light-kanagawa-paper" else None,id))
entries.sort(key=lambda e:e[0].lower())
q=lambda v:'"%s"'%v
def modes(d,l):
    o="  modes:\n"
    for n,m in (("light",l),("dark",d)):
        if m: o+=f"    {n}:\n"+"".join(f"      {k}: {q(v)}\n" for k,v in m.items())
    return o
COMMON='''  # ---- shape, type and metrics (libadwaita) ----------------------------------
  ha-font-family-body: "'Adwaita Sans', Inter, Cantarell, system-ui, sans-serif"
  ha-font-family-code: "'Adwaita Mono', 'Source Code Pro', ui-monospace, monospace"
  ha-font-family-heading: "'Adwaita Sans', Inter, Cantarell, system-ui, sans-serif"
  header-height: "47px"
  ha-content-width-narrow: "624px"
  ha-card-border-radius: "12px"
  ha-card-border-width: "0px"
  ha-card-border-color: "transparent"
  ha-dialog-border-radius: "15px"
  ha-border-radius-md: "9px"
  ha-heading-card-title-font-size: "14px"
  ha-heading-card-title-font-weight: "700"
  ha-view-sections-row-gap: "24px"
  ha-view-sections-column-gap: "24px"
  ha-section-grid-column-gap: "12px"
  ha-section-grid-row-gap: "12px"
  ha-switch-size: "26px"
  ha-switch-width: "46px"
  ha-switch-thumb-size: "20px"
  ha-badge-border-radius: "9999px"
  ha-button-border-radius: "9px"
  dark-divider-opacity: "0.1"
  ha-entity-toggle-switch-size: "26px"
  ha-entity-toggle-switch-width: "46px"
  ha-entity-toggle-switch-thumb-size: "20px"
  # tells adwaita.js that an Adwaita theme is on
  adwaita-theme: "1"
'''
CM=(HERE/"cards.yaml").read_text()
# the first theme of a file holds the styles, the rest point at them
CM1=re.sub(r"^  (card-mod-[a-z-]+): \|",lambda m:f"  {m[1]}: &{m[1]} |",CM,flags=re.M)
CM2="".join(f"  {k}: *{k}\n" for k in re.findall(r"^  (card-mod-[a-z-]+):",CM,re.M))
HEAD="# Adwaita for Home Assistant. Generated by tools/build.py: edit tools/ rather than this file.\n# Needs card-mod (https://github.com/thomasloven/lovelace-card-mod).\n"
base=COMMON+CM
out=HEAD+"Adwaita:\n  card-mod-theme: Adwaita\n"+modes(adw(1),adw(0))+base
O=HERE.parent/"custom_components/adwaita/themes"; O.mkdir(exist_ok=True)
(O/"adwaita.yaml").write_text(out)
f=HEAD+"# Flamingo's themes (https://github.com/nykouu/flamingo). Palettes: Rewaita (GPL-3.0),\n# Zorin OS (GPL-2.0), Yaru (GPL-3.0), Everblush (MIT); see Flamingo's CREDITS.md.\n"
for i,(n,d,l) in enumerate(entries):
    n=n.replace("Rosé","Rosé"); key='"%s"'%n if "'" in n else n
    f+=f"\n{key}:\n"+f'  card-mod-theme: "{n}"\n'+modes(pal(d) if d else None,pal(l) if l else None)+COMMON+(CM2 if i else CM1)
(O/"flamingo.yaml").write_text(f)
print(len(entries),"Flamingo entries:",", ".join(f"{n}{'' if d and l else ' (dark only)' if d else ' (light only)'}" for n,d,l in entries))
print(sorted(set(T)-{x for e in entries for x in e[1:]}))
