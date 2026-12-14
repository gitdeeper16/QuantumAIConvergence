import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle, Circle
import numpy as np
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":10})
NAVY="#1F2D5A"; LLM="#1F5FA8"; QC="#7B4EA3"; GRY="#6B7280"; LG="#F4F6FA"
ST={"A":"#2E8B57","B":"#3A6EA5","C":"#E07B1A","M":"#6B7280"}
OK="#2E8B57"; PART="#E0A81A"; NO="#C0392B"; OPEN="#9CA3AF"
def canvas(w,h,xl,yl):
    fig,ax=plt.subplots(figsize=(w,h),facecolor="white"); ax.set_xlim(0,xl); ax.set_ylim(0,yl); ax.axis("off"); return fig,ax
def box(ax,x,y,w,h,txt="",ec=NAVY,fc="white",fs=9,bold=False,tc="black",lw=1.6,ha="center",pad=0.0):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0.02,rounding_size=0.12",fc=fc,ec=ec,lw=lw))
    if txt: ax.text(x+(w/2 if ha=="center" else 0.15),y+h/2,txt,ha=ha,va="center",fontsize=fs,fontweight="bold" if bold else "normal",color=tc,linespacing=1.25)
def arr(ax,p,q,c="#555",lw=1.4,style="-|>"): ax.add_patch(FancyArrowPatch(p,q,arrowstyle=style,mutation_scale=12,color=c,lw=lw,shrinkA=0,shrinkB=0))
def save(fig,n): fig.savefig(f"figures/{n}.png",dpi=300,bbox_inches="tight",pad_inches=0.15,facecolor="white"); plt.close(fig)

# F1 framework overview
fig,ax=canvas(12,6.6,12,6.6)
ax.text(6,6.35,"Six-axis framework applied to one industrial layer at a time",ha="center",fontsize=12.5,color=NAVY,fontweight="bold")
axes=[("1","Actors and\nmarket structure"),("2","Value model and\nrevenue sources"),("3","Commercial\nmaturity"),("4","Principal\nconstraints"),("5","Marketing claims vs\nverifiable reality"),("6","Actual\ncustomer")]
cx,cy,R=3.6,3.3,2.15
box(ax,cx-0.95,cy-0.55,1.9,1.1,"Industrial\nlayer\n(unit of analysis)",NAVY,"#EEF1F8",9,True)
for i,(n,t) in enumerate(axes):
    a=np.pi/2-i*np.pi/3; x,y=cx+R*np.cos(a),cy+R*np.sin(a)*0.95
    arr(ax,(cx+0.95*np.cos(a)*0.9,cy+0.55*np.sin(a)*1.1),(x-0.0*np.cos(a),y-0.0),"#999",1.1,"-")
    box(ax,x-0.95,y-0.38,1.9,0.76,f"Axis {n}\n{t}",LLM if i%2==0 else QC,"white",8.2,True,lw=1.8)
# evidence pipeline
box(ax,7.1,4.3,4.6,1.55,"",NAVY,LG)
ax.text(9.4,5.6,"Evidentiary classification (per claim)",ha="center",fontsize=9.5,fontweight="bold",color=NAVY)
for i,k in enumerate("ABCM"): box(ax,7.5+i*1.1,4.85,0.95,0.5,k,ST[k],ST[k],11,True,"white")
ax.text(9.4,4.55,"each coded with D (independently verified) or — (not verified)",fontsize=7.6,color=NAVY,ha="center",va="top")
box(ax,7.1,2.75,4.6,1.3,"Claim categories\nEvidence · Hypothesis · Inference · Research agenda\n+ bounded negative claims",NAVY,"white",8.6,False)
box(ax,7.1,0.95,4.6,1.35,"Each layer analysed independently (Sections 3, 4)\nthen compared structurally (Section 5)\nno convergence assumed",NAVY,"#FFF7E8",8.6,False)
arr(ax,(9.4,4.3),(9.4,4.07),NAVY); arr(ax,(9.4,2.75),(9.4,2.32),NAVY)
ax.text(1.2,0.55,"LLM layer (Section 3)",color=LLM,fontweight="bold",fontsize=9); ax.text(1.2,0.2,"Quantum computing layer (Section 4)",color=QC,fontweight="bold",fontsize=9)
save(fig,"Figure_01_Framework_Overview")

# F2 evidence matrix
fig,ax=canvas(12,6.4,12,6.4)
ax.text(6,6.15,"Evidentiary classification: source type and verification status are separate",ha="center",fontsize=12.5,color=NAVY,fontweight="bold")
hdr=["Code","Source type","What it can establish","What it cannot establish"]
xs=[0.2,1.3,4.0,8.2]; ws=[1.0,2.6,4.1,3.6]
for x,w,h in zip(xs,ws,hdr): box(ax,x,5.25,w,0.55,h,NAVY,NAVY,9,True,"white")
rows=[("A","Peer-reviewed publication","A specific result within the\nstated conditions of the paper","Independent replication\n(a separate status, D)"),
("B","Regulatory filing or formal\ncorporate disclosure","That a revenue, contract or activity\nwas reported","That the underlying claim\nis accurate"),
("C","Company announcement or\nvendor-reported case","That the company made the claim","Independent verification\n(unless coded C + D)"),
("M","Market, industry or\npolicy report","An estimate or an analysis","Experimental evidence of\ntechnical performance")]
for i,(c,a,b,d) in enumerate(rows):
    y=4.1-i*1.05
    box(ax,xs[0],y,ws[0],0.9,c,ST[c],ST[c],16,True,"white"); box(ax,xs[1],y,ws[1],0.9,a,ST[c],"white",8.6); box(ax,xs[2],y,ws[2],0.9,b,ST[c],"white",8.6); box(ax,xs[3],y,ws[3],0.9,d,ST[c],"#FDF3F1",8.6)
box(ax,0.2,0.0,5.6,0.72,"D  Independent verification: a party independent of the\nclaim-maker directly verified the specific claim",OK,"#EEF8F2",8.4)
box(ax,6.0,0.0,5.8,0.72,"—  Not independently verified: none located within\nthe scope of the review (default for A, B, C, M)",OPEN,"#F3F4F6",8.4)
save(fig,"Figure_02_Evidence_Classification")

# F3 categories x sections
fig,ax=canvas(11,5.4,11,5.4)
ax.text(5.5,5.15,"Claim categories and the sections where each may appear",ha="center",fontsize=12.5,color=NAVY,fontweight="bold")
secs=["§3 LLM","§4 Quantum","§5 Synthesis","§6 Discussion","§7 Agenda"]
cats=[("Evidence",[1,1,0,0,0],'"Source X reports…"'),("Hypothesis",[1,1,1,0,1],'"We hypothesise…"'),("Inference",[0,0,1,1,0],'"The comparison suggests…"'),("Research agenda",[0,0,0,0,1],'"Future work may investigate…"'),("Bounded negative claim",[1,1,1,0,0],'"Within the scope…, none located"')]
for j,s in enumerate(secs): box(ax,3.2+j*1.35,4.2,1.25,0.55,s,NAVY,NAVY,8.4,True,"white")
for i,(c,v,m) in enumerate(cats):
    y=3.35-i*0.8
    box(ax,0.2,y,2.9,0.65,c,NAVY,"#EEF1F8",9,True)
    for j,f in enumerate(v): box(ax,3.2+j*1.35,y,1.25,0.65,"permitted" if f else "",OK if f else "#D1D5DB","#EEF8F2" if f else "#F9FAFB",8,False,OK)
    ax.text(10.2,y+0.32,m,fontsize=7.6,color=GRY,ha="left",va="center",style="italic",clip_on=False)
ax.text(5.5,-0.05,"Statements from different categories are not combined within a single sentence.",ha="center",fontsize=8.8,color=NAVY)
save(fig,"Figure_03_Claim_Categories")

# F4 LLM architecture
fig,ax=canvas(12.5,6.8,12.5,6.8)
ax.text(6.25,6.55,"LLM layer: three actor levels and six dimensions of value control",ha="center",fontsize=12.5,color=NAVY,fontweight="bold")
lv=[("Level 1  Foundation-model and hyperscaler providers","OpenAI · Anthropic · Google · Meta · Mistral\nhyperscaler compute and cloud (Google, Microsoft, Amazon)",5.0),
("Level 2  Orchestration and infrastructure providers","LangChain · LlamaIndex · Vercel · Pinecone · AWS Bedrock",3.4),
("Level 3  Application, vertical AI, agent-wrapper providers","end-user products on Levels 1 and 2; lower barriers, thinner margins",1.8)]
for t,a,y in lv:
    box(ax,0.2,y,6.6,1.25,"",LLM,"#EEF3FB"); ax.text(0.4,y+0.95,t,fontsize=9,fontweight="bold",color=LLM); ax.text(0.4,y+0.4,a,fontsize=8.2,linespacing=1.3)
arr(ax,(3.5,5.0),(3.5,4.7),LLM); arr(ax,(3.5,3.4),(3.5,3.1),LLM)
ax.text(3.5,1.3,"dependencies run downward (commercial, largely reversible)",ha="center",fontsize=8.2,color=LLM,style="italic")
dims=[("1","Foundation-model switching","C + M"),("2","Compute and cloud dependency","B + M"),("3","Proprietary customer data","C + M"),("4","Orchestration lock-in","C + A (hyp.)"),("5","Customer distribution","C + M"),("6","Evaluation and reliability","A + C")]
ax.text(9.6,6.0,"Six dimensions (analytical categories)",ha="center",fontsize=9.5,fontweight="bold",color=NAVY)
for i,(n,t,s) in enumerate(dims):
    y=5.1-i*0.85
    box(ax,7.3,y,0.5,0.65,n,LLM,LLM,10,True,"white"); box(ax,7.85,y,3.15,0.65,t,LLM,"white",8.6); box(ax,11.05,y,1.25,0.65,s,GRY,"#F3F4F6",8,True)
save(fig,"Figure_04_LLM_Architecture")

# F5 LLM maturity
fig,ax=canvas(12.5,6.2,12.5,6.2)
ax.text(6.25,5.95,"LLM layer: commercial maturity reported as separate answers, not a score",ha="center",fontsize=12.5,color=NAVY,fontweight="bold")
ax.text(0.3,5.35,"Four indicators (Axis 3)",fontsize=10,fontweight="bold",color=NAVY)
ind=[("(i) Paying customers across segments","Documented",OK),("(ii) Documented production deployments","Partial (vendor-reported, C)",PART),("(iii) Revenue diversification","Documented (B + C + M)",OK),("(iv) Stable unit economics at scale","Open",OPEN)]
for i,(t,s,c) in enumerate(ind):
    y=4.5-i*0.95; box(ax,0.3,y,3.6,0.75,t,NAVY,"white",8.8); box(ax,4.0,y,2.5,0.75,s,c,c,8.6,True,"white")
ax.text(7.2,5.35,"Three evidentiary questions",fontsize=10,fontweight="bold",color=NAVY)
q=[("Q3  Documented production deployment","ongoing operations; documentary evidence","partial",PART),("Q2  Documented professional use","disclosures, case studies, reports","supported",OK),("Q1  Can it perform a professional task?","experimental studies under study conditions","supported",OK)]
for i,(t,s,st,c) in enumerate(q):
    y=4.5-(2-i)*0.0-i*1.25
    box(ax,7.2,y-0.3,3.7,1.05,"",c,"white"); ax.text(7.35,y+0.45,t,fontsize=8.6,fontweight="bold"); ax.text(7.35,y+0.05,s,fontsize=7.8,color=GRY)
    box(ax,11.2,y-0.1,1.1,0.65,st,c,c,8.4,True,"white")
ax.text(7.2,0.6,"An experimental study answers Q1; it does not by itself answer Q3.",fontsize=8.8,color=NAVY,style="italic")
ax.text(0.3,0.6,"No composite maturity score is produced.",fontsize=8.8,color=NAVY,style="italic")
save(fig,"Figure_05_LLM_Maturity")

# F6 quantum stack + modalities
fig,ax=canvas(12.5,7.3,12.5,7.3)
ax.text(6.25,6.95,"Quantum computing layer: six-level supply stack and hardware modalities",ha="center",fontsize=12.5,color=NAVY,fontweight="bold")
st=[("Level 1  Materials and basic hardware","dilution refrigeration · control electronics · helium-3"),("Level 2  Qubit construction and control","qubit makers · packaging · control-system integrators"),("Level 3  Error correction","Riverlane · Google · IBM · Quantinuum · academic consortia"),("Level 4  Cloud access","IBM Quantum · AWS Braket · Azure Quantum · Google Quantum AI"),("Level 5  Software and frameworks","Qiskit · Cirq · PennyLane · Q# · CUDA Quantum"),("Level 6  Services and consulting","exploratory and pilot-stage enterprise engagements")]
for i,(t,a) in enumerate(st):
    y=5.4-i*0.92; box(ax,0.2,y,6.5,0.78,"",QC,"#F4EEF9"); ax.text(0.35,y+0.52,t,fontsize=8.8,fontweight="bold",color=QC); ax.text(0.35,y+0.2,a,fontsize=7.8)
ax.text(9.5,6.5,"Hardware modalities",ha="center",fontsize=10,fontweight="bold",color=NAVY)
mods=[("Superconducting","IBM · Google · Rigetti · IQM","dil. fridge: yes",NO),("Trapped ion","IonQ · Quantinuum","—",GRY),("Photonic","PsiQuantum · Xanadu","no He-3",OK),("Neutral atom","Pasqal · QuEra · Atom Comp. · Infleqtion","no dil. fridge",OK),("Quantum annealing","D-Wave (specialised, not general-purpose)","separate",PART)]
for i,(m,a,h,c) in enumerate(mods):
    y=5.5-i*1.0; box(ax,7.2,y,3.5,0.85,"",QC,"white"); ax.text(7.35,y+0.58,m,fontsize=9,fontweight="bold",color=QC); ax.text(7.35,y+0.22,a,fontsize=7.4)
    box(ax,10.8,y+0.1,1.6,0.65,h,c,c,7.6,True,"white")
ax.text(9.8,0.35,"He-3 dependency is partial, not general (superconducting and\nsemiconducting-spin platforms; not photonic or neutral-atom)",ha="center",fontsize=8,color=NAVY,style="italic")
save(fig,"Figure_06_Quantum_Stack")

# F7 quantum maturity + cases
fig,ax=canvas(12.5,6.7,12.5,6.7)
ax.text(6.25,6.5,"Quantum layer: four separate maturity levels and the annealing deployment cases",ha="center",fontsize=12.5,color=NAVY,fontweight="bold")
lvls=[("4","Economic value exceeding the best classical method\non a commercially relevant problem","Not achieved",NO),("3","Long fault-tolerant computations at scale","Not achieved",NO),("2","Logical-qubit reliability improvement over physical qubits","Partially achieved",PART),("1","Experimental error correction below threshold","Achieved",OK)]
for i,(n,t,s,c) in enumerate(lvls):
    y=4.6-i*1.15; w=3.2+ (3-i)*0.0
    box(ax,0.3,y,0.6,0.9,n,c,c,14,True,"white"); box(ax,0.95,y,4.4,0.9,t,c,"white",8.2); box(ax,5.4,y,1.5,0.9,s,c,c,8,True,"white")
ax.text(0.3,6.0,"Maturity levels (cannot be collapsed)",fontsize=10,fontweight="bold",color=NAVY)
ax.text(7.5,6.0,"Annealing cases (D-Wave; separate from general-purpose QC)",fontsize=10,fontweight="bold",color=NAVY)
cs=[("Pattison Food Group","delivery scheduling","Disclosed deployment\n(B recorded; C story)",PART),("Ford Otosan","vehicle sequencing, hybrid solver","Vendor-reported\nproduction (C)",PART),("BASF","filling-facility scheduling","Proof of concept (C)\nnot production",OPEN)]
for i,(n,a,s,c) in enumerate(cs):
    y=4.6-i*1.3; box(ax,7.5,y,4.9,1.1,"",c,"white"); ax.text(7.65,y+0.78,n,fontsize=9,fontweight="bold"); ax.text(7.65,y+0.45,a,fontsize=7.8,color=GRY); ax.text(7.65,y+0.1,s.replace("\n"," "),fontsize=7.6,color=c,fontweight="bold")
ax.text(7.5,0.45,"No independently verified (D) advantage over the best\nclassical method located for any case (within scope).",fontsize=8.2,color=NAVY,style="italic")
save(fig,"Figure_07_Quantum_Maturity")

# F8 dependency comparison
fig,axs=plt.subplots(1,2,figsize=(12.5,5.6),facecolor="white")
for ax in axs: ax.set_xlim(0,6); ax.set_ylim(0,6); ax.axis("off")
ax=axs[0]; ax.set_title("LLM layer: dependencies run downward",color=LLM,fontweight="bold",fontsize=11)
for t,y in (("Applications (L3)",4.8),("Orchestration (L2)",3.3),("Foundation models (L1)",1.8),("Hyperscaler compute / cloud",0.4)):
    box(ax,1.0,y,4.0,0.95,t,LLM,"#EEF3FB",9,True)
for y in (4.8,3.3,1.8): arr(ax,(3,y),(3,y-0.55),LLM,2)
ax.text(3,-0.35,"commercial dependencies, largely reversible by\nsubstitution at the model layer (C + M)",ha="center",fontsize=8.2,style="italic",color=LLM)
ax=axs[1]; ax.set_title("Quantum layer: dependencies run laterally and downward",color=QC,fontweight="bold",fontsize=11)
box(ax,0.3,4.6,5.4,1.0,"Users (research, enterprise)",QC,"#F4EEF9",9,True)
for i,t in enumerate(("Superconducting","Photonic","Neutral atom")): box(ax,0.3+i*1.85,2.9,1.7,1.0,t,QC,"white",8.4,True)
for i in range(3): arr(ax,(1.15+i*1.85,4.6),(1.15+i*1.85,3.95),QC,2)
box(ax,0.3,0.9,2.6,1.0,"Dilution refrigeration\n(He-3)",NO,"#FDF1EF",8.2,True); box(ax,3.1,0.9,2.6,1.0,"Control electronics",GRY,"#F3F4F6",8.2,True)
arr(ax,(1.15,2.9),(1.15,1.95),NO,2); arr(ax,(3.0,2.9),(4.0,1.95),GRY,2); arr(ax,(4.85,2.9),(4.6,1.95),GRY,1.2)
ax.text(3,-0.35,"technical dependencies, largely non-substitutable at the\nhardware level; He-3 partial (M)",ha="center",fontsize=8.2,style="italic",color=QC)
fig.suptitle("Direction and reversibility of dependencies (structural comparison)",color=NAVY,fontweight="bold",fontsize=12.5,y=1.0)
save(fig,"Figure_08_Dependency_Structures")

# F9 comparison matrix
fig,ax=canvas(13,6.6,13,6.6)
ax.text(6.5,6.35,"Comparative synthesis: structural similarities and differences by axis",ha="center",fontsize=12.5,color=NAVY,fontweight="bold")
rows=[("1 Actors and market structure","Infrastructure-level concentration (B/C + M)","3 functional levels vs modality classes"),("2 Value model and revenue","Government/enterprise spans; M-estimated sizes","Production revenue broad (LLM) vs annealing only (QC)"),("3 Commercial maturity","Partial production use; unit economics open","4 indicators (LLM) vs 4 separate levels (QC)"),("4 Principal constraints","Multi-constraint sets, none elevated","Operational/commercial vs technical/prerequisite"),("5 Marketing vs reality","Discourse scope exceeds documented deployment","Scope of capability vs maturity of technology"),("6 Actual customer","Differentiated customers, distinct logic","Broad commercial base vs government/research")]
box(ax,0.2,5.35,3.0,0.5,"Axis",NAVY,NAVY,9,True,"white"); box(ax,3.3,5.35,4.7,0.5,"Structural similarity",OK,OK,9,True,"white"); box(ax,8.1,5.35,4.7,0.5,"Structural difference",NO,NO,9,True,"white")
for i,(a,s,d) in enumerate(rows):
    y=4.5-i*0.9
    box(ax,0.2,y,3.0,0.75,a,NAVY,"#EEF1F8",8.4,True); box(ax,3.3,y,4.7,0.75,s,OK,"#EEF8F2",8); box(ax,8.1,y,4.7,0.75,d,NO,"#FDF1EF",8)
ax.text(6.5,-0.3,"The comparison is structural, not a comparison of technical performance; no convergence is established.",ha="center",fontsize=8.8,color=NAVY,style="italic")
save(fig,"Figure_09_Comparative_Matrix")

# F10 registry composition
reg=[("LLM-3.1-01","Evidence",["M","A"]),("LLM-3.1-02","Evidence",["B","M"]),("LLM-3.1-03","Hypothesis",["C","A"]),
("LLM-3.3-01","Evidence",["A"]),("LLM-3.3-02","Evidence",["A"]),("LLM-3.3-03","Evidence",["A"]),("LLM-3.3-04","Evidence",["C"]),("LLM-3.3-05","Evidence",["C"]),
("LLM-3.3-06","Bounded negative",[]),("LLM-3.3-07","Bounded negative",[]),("LLM-3.3-08","Bounded negative",[]),("LLM-3.3-09","Bounded negative",[]),
("LLM-3.5-01","Discourse pattern",["M","C"]),("LLM-3.5-02","Discourse pattern",["M"]),("LLM-3.5-03","Discourse pattern",["M"]),
("Q-4.1-01","Evidence",["M","C"]),("Q-4.1-02","Evidence",["M"]),("Q-4.2-01","Evidence",["M"]),("Q-4.2-02","Evidence",["B","C"]),
("Q-4.3-01","Evidence",["A"]),("Q-4.3-02","Evidence",["A"]),("Q-4.3-03","Evidence",["A"]),("Q-4.3-04","Evidence",["B","C"]),("Q-4.3-05","Evidence",["C"]),("Q-4.3-06","Evidence",["C"]),
("Q-4.3-07","Bounded negative",[]),("Q-4.3-08","Bounded negative",[]),("Q-4.5-01","Discourse pattern",["M"]),
("C-5.1-01","Inference",[]),("C-5.1-02","Inference",[]),("C-5.1-03","Bounded negative",[])]
import collections,json
json.dump(reg,open("registry.json","w"))
cats=["Evidence","Bounded negative","Discourse pattern","Hypothesis","Inference"]
sec=lambda i:"§3 LLM" if i.startswith("LLM") else ("§4 Quantum" if i.startswith("Q") else "§5 Synthesis")
secs=["§3 LLM","§4 Quantum","§5 Synthesis"]
cnt={(s,c):0 for s in secs for c in cats}
for i,c,_ in reg: cnt[(sec(i),c)]+=1
fig,axs=plt.subplots(1,2,figsize=(12.5,5.2),facecolor="white",gridspec_kw={"width_ratios":[1.4,1]})
ax=axs[0]; ax.set_facecolor(LG); ax.grid(axis="y",color="#C9CFDA"); ax.set_axisbelow(True)
colors=[OK,"#9CA3AF",PART,"#3A6EA5",QC]
bottom=np.zeros(3)
for c,col in zip(cats,colors):
    v=np.array([cnt[(s,c)] for s in secs]); ax.bar(secs,v,bottom=bottom,color=col,label=c,width=0.55,zorder=3)
    for k,(vv,bb) in enumerate(zip(v,bottom)):
        if vv: ax.text(k,bb+vv/2,str(vv),ha="center",va="center",color="white",fontweight="bold")
    bottom+=v
for k,t in enumerate(bottom): ax.text(k,t+0.3,f"n = {int(t)}",ha="center",fontsize=9,fontweight="bold")
ax.set_ylabel("Registry entries"); ax.set_title("Claim categories by section",color=NAVY,fontweight="bold"); ax.legend(frameon=True,facecolor="white",fontsize=8.5,loc="upper right"); ax.set_ylim(0,19)
for s in ("top","right"): ax.spines[s].set_visible(False)
ax=axs[1]; ax.set_facecolor(LG); ax.grid(axis="x",color="#C9CFDA"); ax.set_axisbelow(True)
sc=collections.Counter(t for _,_,ts in reg for t in ts)
ks=["A","B","C","M"]; ax.barh(ks[::-1],[sc[k] for k in ks[::-1]],color=[ST[k] for k in ks[::-1]],zorder=3,height=0.55)
for y,k in enumerate(ks[::-1]): ax.text(sc[k]+0.2,y,str(sc[k]),va="center",fontweight="bold")
nn=sum(1 for _,_,ts in reg if not ts)
ax.set_title("Source-type codes (per claim; a claim may carry several)",color=NAVY,fontweight="bold",fontsize=9.5); ax.set_xlabel(f"Number of codes\n({nn} entries carry no source-type code; no entry is coded D)",fontsize=8.5); ax.set_xlim(0,max(sc.values())+9)
for s in ("top","right"): ax.spines[s].set_visible(False)
fig.suptitle("Composition of the claim-registry excerpt (Appendix A, n = 31); describes the registry, not the literature",color=NAVY,fontweight="bold",fontsize=11.5)
save(fig,"Figure_10_Registry_Composition")

# F11 hypotheses
fig,ax=canvas(12.5,5.6,12.5,5.6)
ax.text(6.25,5.35,"Hypotheses H1 to H5: recorded for investigation, none tested in this paper",ha="center",fontsize=12.5,color=NAVY,fontweight="bold")
hs=[("H1","Middleware","A layer could mediate between LLM systems and quantum resources"),("H2","Workflow complementarity","LLM capabilities could be used in quantum workflows, or vice versa"),("H3","Convergence pathway","Layers converge if error correction is achieved at scale and LLM needs change"),("H4","Divergence pathway","LLM consolidates as a broad layer; quantum as specialised instrumentation"),("H5","Structural similarity","Section 5.2 similarities may generalise to other emerging layers")]
for i,(k,t,d) in enumerate(hs):
    y=4.15-i*0.88; box(ax,0.3,y,0.8,0.7,k,NAVY,NAVY,12,True,"white"); box(ax,1.15,y,2.9,0.7,t,NAVY,"#EEF1F8",9,True); box(ax,4.1,y,6.5,0.7,d,NAVY,"white",8.2); box(ax,10.7,y,1.6,0.7,"not tested",OPEN,"#F3F4F6",8.4,True,GRY)
save(fig,"Figure_11_Hypotheses")
print("ok")
