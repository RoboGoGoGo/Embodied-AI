"""Render the authored Basics teaching diagrams; no simulator or model is run.

Optional authoring dependency: tools/requirements-figures.txt.
Run from any directory; images and a content inventory are written beside the lessons.
"""
from pathlib import Path
import hashlib
import json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, Circle
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'assets/basics/diagrams'
OUT.mkdir(parents=True, exist_ok=True)
BLUE, INK, MUTED, AMBER = '#2563eb', '#152235', '#52718f', '#92400e'
PALE, LINE, WARM = '#edf3ff', '#b7c9de', '#fff4df'
plt.rcParams.update({'font.family':'DejaVu Sans', 'font.size':13, 'text.color':INK,
                     'axes.labelcolor':INK, 'xtick.color':MUTED, 'ytick.color':MUTED,
                     'axes.spines.top':False, 'axes.spines.right':False,
                     'savefig.facecolor':'white'})
records=[]

def canvas(title, height=9):
    fig, ax = plt.subplots(figsize=(4.8, height*.48), dpi=200)
    fig.subplots_adjust(left=0, right=1, top=1, bottom=0)
    ax.set(xlim=(0,10),ylim=(0,height));ax.axis('off')
    text(ax,5,height-.55,title,14,weight='bold')
    return fig,ax

def text(ax,x,y,s,size=13,**kw):
    return ax.text(x,y,s,ha='center',va='center',fontsize=size,linespacing=1.4,**kw)

def box(ax,y,s,x=1.5,w=7,h=1.1,fill=PALE,edge=LINE,size=13):
    ax.add_patch(FancyBboxPatch((x,y-h/2),w,h,boxstyle='round,pad=0.08,rounding_size=0.14',
                               linewidth=1.1,edgecolor=edge,facecolor=fill))
    text(ax,x+w/2,y,s,size)

def arrow(ax,x1,y1,x2,y2,dashed=False,color=BLUE):
    ax.annotate('',xy=(x2,y2),xytext=(x1,y1),arrowprops=dict(arrowstyle='-|>',
                lw=1.5,color=color,linestyle='--' if dashed else '-',mutation_scale=12))

def save(fig,name,lesson,description):
    file=OUT/(name+'.png')
    fig.savefig(file,dpi=200,metadata={'Software':'Matplotlib; authored teaching diagram'})
    plt.close(fig)
    # Strip nonessential metadata and losslessly optimize the plotted pixels.
    with Image.open(file) as image:
        image.convert('RGB').save(file,optimize=True)
    with Image.open(file) as image:
        width,height=image.size
    records.append(dict(file=file.name,lesson=lesson,description=description,width=width,height=height,
                        bytes=file.stat().st_size,sha256=hashlib.sha256(file.read_bytes()).hexdigest()))

fig,ax=canvas('Feedback closes the action loop',11)
ys=[9,7.3,5.6,3.9,2.2]
for y,s in zip(ys,['Sensors\nWhat was measured?','Estimate\nWhat probably happened?','Policy\nWhich action now?','Controller\nTrack the requested motion','World and robot\nWhat actually changed?']): box(ax,y,s)
for y1,y2 in zip(ys,ys[1:]): arrow(ax,5,y1-.63,5,y2+.63)
ax.plot([1.42,.55,.55,1.42],[2.2,2.2,9,9],color=BLUE,lw=1.5)
arrow(ax,.6,9,1.42,9)
text(ax,5,.55,'Feedback can use an unchanged policy.',12,color=MUTED)
save(fig,'01-feedback-loop',1,'Measurement, estimate, policy, controller and world form a feedback loop; feedback need not change a learned parameter.')

fig,ax=canvas('Same cup, different visibility',9)
ax.plot([.6,9.4],[2,2],color=LINE,lw=3)
ax.add_patch(Rectangle((6.5,2),1.15,1.4,facecolor=PALE,edgecolor=BLUE,lw=2))
text(ax,7.1,1.35,'Cup',14)
ax.add_patch(Rectangle((6.35,6.5),1.45,.8,facecolor=PALE,edgecolor=BLUE))
text(ax,7.05,7.8,'Overhead camera',13)
arrow(ax,7.05,6.4,7.05,3.5)
text(ax,8.5,5,'Clear\nview',12,color=BLUE)
ax.add_patch(Rectangle((.7,3),1.45,.8,facecolor=PALE,edgecolor=BLUE))
text(ax,2.1,4.5,'Wrist camera',13)
arrow(ax,2.2,3.4,4.3,3.4)
ax.add_patch(Rectangle((4.35,2),.7,2.1,facecolor='#d5dfea',edgecolor=MUTED))
text(ax,4.7,4.8,'Finger\nblocks ray',12)
ax.plot([5.1,6.4],[3.4,3.4],color=AMBER,ls='--',lw=1.5)
text(ax,5,.45,'Schematic side view; not to scale.',12,color=MUTED)
save(fig,'02-sensor-visibility',2,'The overhead camera has a clear ray to the cup while a finger blocks the wrist camera ray; schematic, not a hardware layout.')

fig,axes=plt.subplots(2,1,figsize=(4.8,5.8),dpi=200,sharex=True)
fig.subplots_adjust(left=.19,right=.94,top=.87,bottom=.13,hspace=.55)
fig.suptitle('Agreement can still be biased',fontsize=14,fontweight='bold',y=.97)
for ax,values,title in zip(axes,[[24.8,25.2,25],[29,31,30]],['Shared offset: mean = 25 cm','Varying readings: mean = 30 cm']):
    ax.axhline(30,color=MUTED,ls='--',lw=1.2)
    ax.plot([1,2,3],values,'o-',color=BLUE,lw=1.5,ms=7)
    ax.set(ylim=(23,33),yticks=[25,30],xticks=[1,2,3],ylabel='Reading (cm)')
    ax.set_title(title,fontsize=12,pad=10)
    ax.text(3.05,30,'True\n30',fontsize=11,va='center',color=MUTED)
axes[1].set_xlabel('Repeated measurement')
save(fig,'02-bias-and-noise',2,'Authored readings 24.8, 25.2 and 25.0 average 25 cm despite a true 30 cm gap; 29, 31 and 30 average 30 cm.')

fig,ax=canvas('A reading describes capture time',9)
for y,s in [(7.2,'Capture image\nRecorded gap = 40 cm'),(5.1,'Movement since capture\nEstimated travel = 14 cm'),(3,'Use the arriving image\nEstimated gap = 40 − 14 = 26 cm')]:box(ax,y,s,size=12)
arrow(ax,5,6.57,5,5.74);arrow(ax,5,4.47,5,3.64)
text(ax,5,1.5,'If actual travel was only 10 cm,\nthe true current gap is 30 cm.',12,color=AMBER)
text(ax,5,.5,'Event order shown; not a time-scale plot.',11,color=MUTED)
save(fig,'02-observation-timing',2,'A 40 cm image measurement minus estimated travel of 14 cm gives a 26 cm current estimate; if travel was 10 cm, the true gap is 30 cm.')

fig,ax=canvas('One point, two coordinate frames',9)
arrow(ax,1.8,2,9,2);arrow(ax,1.8,2,1.8,7)
text(ax,8.5,1.4,'table x',12);text(ax,1.7,7.55,'table y',12)
text(ax,1.4,1.35,'(0, 0)',11)
arrow(ax,5.8,4,5.8,7.2);arrow(ax,5.8,4,3.3,4)
text(ax,7,7,'camera x',12);text(ax,3.2,4.7,'camera y',12)
ax.plot(5.8,4,'o',color=INK,ms=5);ax.plot(5.8,6,'o',color=BLUE,ms=8)
text(ax,7.2,6,'Point P',13,color=BLUE)
text(ax,6.6,3.2,'Camera origin:\n(0.20, 0.10) m',11)
text(ax,5,.55,'P in camera: (0.10, 0.00) m\nP in table: (0.20, 0.20) m',12)
save(fig,'03-coordinate-frames',3,'The camera origin is (0.20, 0.10) metres in the table frame; camera x points along table y, so camera point (0.10, 0) becomes table point (0.20, 0.20).')

fig,ax=plt.subplots(figsize=(4.8,6),dpi=200)
fig.subplots_adjust(left=.17,right=.97,bottom=.18,top=.87)
ax.set(xlim=(0,8),ylim=(0,21),yticks=[0,5,10,13,16,20],xticks=[],ylabel='Height above table (cm)')
ax.set_title('Check the lowest possible bottom',fontsize=13,pad=16,fontweight='bold')
ax.add_patch(Rectangle((.8,0),2.4,13,facecolor='#d5dfea',edgecolor=MUTED))
ax.add_patch(Rectangle((.8,13.5),2.4,5,facecolor=PALE,edgecolor=BLUE,lw=2))
ax.plot([.6,3.4],[16,16],color=BLUE,ls='--');text(ax,1.95,6,'Divider\nmaximum\n13 cm',12)
text(ax,5.6,18,'Block height\n5 cm',12)
ax.annotate('Lowest bottom\n13.5 cm',xy=(3.25,13.5),xytext=(4.2,15.6),fontsize=11,
            arrowprops=dict(arrowstyle='-',color=BLUE),ha='left',va='center')
ax.annotate('Gap: 0.5 cm',xy=(3.25,13.25),xytext=(4.2,11),fontsize=11,
            arrowprops=dict(arrowstyle='-',color=AMBER),ha='left',va='center',color=AMBER)
fig.text(.5,.06,'Centre: 16.5 − 0.5 = 16 cm\nBottom: 16 − 2.5 = 13.5 cm',ha='center',fontsize=12,linespacing=1.5)
save(fig,'03-clearance',3,'Under the supplied bounds the actual centre is as low as 16 cm, the block bottom 13.5 cm, and the divider as high as 13 cm, leaving 0.5 cm geometric clearance.')

fig,ax=canvas('Examples shape later action choices',11)
for y,s in [(9,'Teleoperate and record\nObservation + teacher action'),(7.1,'Train a policy\nPredict action; compare with label'),(5.2,'Execute autonomously\nIts own actions change the next input')]:box(ax,y,s,size=12)
arrow(ax,5,8.37,5,7.74);arrow(ax,5,6.47,5,5.84)
box(ax,3.1,'A: centred examples only\nAt −1 cm, lookup still chooses close',fill=WARM,size=12)
box(ax,1.3,'B: correction examples included\nAt −1 cm, lookup chooses left',size=12)
save(fig,'04-demonstration-coverage',4,'Teleoperated observation-action pairs train a policy, which later visits states through its own actions; the authored nearest-example baseline closes at minus 1 cm with dataset A and moves left with dataset B.')

fig,ax=canvas('Experience can change an estimate',12)
for y,s in [(10.1,'Policy selects an action'),(8.4,'World produces a consequence'),(6.7,'Record observation, action,\nreward and next observation'),(5,'Learning update\nRetain a changed policy or estimate')]:box(ax,y,s,size=12)
for y in [10.1,8.4,6.7]:arrow(ax,5,y-.63,5,y-1.7+.63)
ax.plot([1.4,.5,.5,1.4],[5,5,10.1,10.1],color=BLUE,lw=1.5);arrow(ax,.5,10.1,1.4,10.1)
text(ax,5,3.5,'Authored four-step reward sequence',12)
for x,value in zip([1.2,3.7,6.2,8.7],['−1','−1','−1','+10']):
    ax.add_patch(Circle((x,2.5),.47,facecolor=PALE,edgecolor=BLUE));text(ax,x,2.5,value,13)
for x in [1.8,4.3,6.8]:arrow(ax,x,2.5,x+1.25,2.5)
text(ax,5,1.25,'Undiscounted return = 7\nDiscounted return (γ = 0.9) = 4.58',12)
text(ax,5,.35,'Reward and task completion are separate checks.',11,color=MUTED)
save(fig,'05-reward-learning',5,'Interaction produces experience for retained updates; the authored reward sequence minus 1, minus 1, minus 1, plus 10 has return 7 or discounted return 4.58 at gamma 0.9.')

fig,ax=canvas('Observe before planning again',11)
for y,s in [(9,'Start: measured gap = 28 cm\nModel response g = 14'),(7.1,'Plan and execute one full command\nPredicted next gap = 14 cm'),(5.2,'Read the next observation\nMeasured next gap = 16 cm'),(3.3,'Replan from the measured 16 cm\nThe model may still use g = 14')]:box(ax,y,s,size=12)
for y in [9,7.1,5.2]:arrow(ax,5,y-.63,5,y-1.9+.63)
box(ax,1.3,'Optional model update\nObserved travel: 28 − 16 = 12 cm\nOne-sample proposal: g = 12',h=1.4,fill=WARM,size=12)
arrow(ax,8.7,4.9,8.7,1.3,dashed=True,color=AMBER)
text(ax,5,.2,'A revised plan is not automatically a learned model.',10,color=MUTED)
save(fig,'06-replanning',6,'Starting from a 28 cm gap with gain 14, a full command predicts 14 cm remaining but observation shows 16; replanning can retain gain 14, while a separate one-sample fit proposes gain 12.')

fig,ax=canvas('Ground the instruction in this scene',11)
box(ax,9,'“Put the red block in the blue tray”',size=12)
box(ax,7.1,'Red block\nTARGET',x=.5,w=4,h=1.2,fill='#fff1ed',size=12)
box(ax,7.1,'Green block\nDISTRACTOR',x=5.5,w=4,h=1.2,fill='#f0f5ee',size=12)
arrow(ax,3,8.35,2.5,7.78)
box(ax,5.2,'Blue tray: DESTINATION\nRequested relation: supported inside',size=12)
arrow(ax,2.5,6.42,2.5,5.84)
box(ax,3.3,'Approach → grasp → transport\nAdvance using observed evidence',size=12)
arrow(ax,5,4.57,5,3.94)
box(ax,1.4,'Place and release\nCheck the object, support and hand',size=12)
arrow(ax,5,2.67,5,2.04)
save(fig,'07-language-grounding',7,'The instruction selects the red target, not the green distractor, and specifies supported placement inside the blue tray; approach, grasp, transport and release require observed stage evidence.')

fig,ax=canvas('Separate development from testing',12)
for y,s in [(10,'Training episodes\nFit candidate parameters'),(8.3,'Validation episodes\nChoose settings and candidates'),(6.6,'Held-out test episodes\nFreeze choices, then report outcomes')]:box(ax,y,s,size=12)
text(ax,5,5.4,'Keep these episode groups separate.',12,color=MUTED)
for y,label,success in [(4.2,'Familiar: 4/4',4),(2.8,'Changed: 1/4',1)]:
    text(ax,5,y+.55,label,12)
    for i,x in enumerate([2,4,6,8]):
        ax.add_patch(Circle((x,y-.1),.35,facecolor=BLUE if i<success else 'white',edgecolor=BLUE,lw=1.3))
        text(ax,x,y-.1,'✓' if i<success else '×',12,color='white' if i<success else BLUE)
text(ax,5,1.45,'Pooled: 5/8 = 62.5%',14,weight='bold')
text(ax,5,.55,'The average hides the changed-condition failures.',11,color=MUTED)
save(fig,'08-evaluation-splits',8,'Training, validation and test episodes have distinct roles; four familiar successes and one changed-condition success yield five out of eight overall, hiding the condition difference.')

fig,ax=plt.subplots(figsize=(4.8,5.3),dpi=200)
fig.subplots_adjust(left=.16,right=.96,top=.78,bottom=.29)
ax.set_title('Target gain can hide source loss',fontsize=13,fontweight='bold',pad=48)
x=[0,1];before=[4,1];after=[2,4]
a=ax.bar([v-.18 for v in x],before,.32,label='Frozen source policy',color=BLUE)
b=ax.bar([v+.18 for v in x],after,.32,label='Adapted candidate',facecolor='white',edgecolor=BLUE,hatch='///')
for bars in [a,b]:ax.bar_label(bars,labels=[str(int(v.get_height()))+'/5' for v in bars],padding=4,fontsize=12)
ax.set(ylim=(0,5.5),yticks=[0,1,2,3,4,5],xticks=x,xticklabels=['Source\nretention','Target\nadaptation'],ylabel='Successful attempts (out of 5)')
ax.legend(loc='lower center',bbox_to_anchor=(.5,1.02),fontsize=10,frameon=False)
fig.text(.5,.045,'Source: −40 percentage points\nTarget: +60 percentage points',ha='center',fontsize=12,linespacing=1.5)
save(fig,'09-transfer-retention',9,'The authored frozen policy succeeds on source 4/5 and target 1/5; adaptation changes these to 2/5 and 4/5, a source drop of 40 percentage points and target gain of 60.')

fig,ax=canvas('Policy change and procedure change',12)
box(ax,10,'Execution loop\nObserve → act → observe\nA policy can remain fixed',h=1.5,size=12)
box(ax,7.7,'Learning loop\nCollect → update → test\nRetain a policy or model',h=1.5,size=12)
arrow(ax,5,9.1,5,8.58)
box(ax,5.4,'Procedure change\nAlter what to collect or how to update\nIdentify the retained rule',h=1.5,fill=WARM,size=12)
arrow(ax,8.8,5.4,8.8,7.7,dashed=True,color=AMBER)
text(ax,5,3.9,'Test the changed rule on later problems',12)
box(ax,2.2,'Compare with a fixed procedure\nMatch resources; use fresh conditions\nRecheck earlier competence',h=1.65,size=12)
ax.plot([1.1,.7,.7,1.1],[5.4,5.4,2.2,2.2],color=AMBER,lw=1.5)
arrow(ax,1.1,2.2,1.4,2.2,color=AMBER)
text(ax,5,.65,'A better policy alone does not establish\na better way to produce the next policy.',12,color=MUTED)
save(fig,'10-improvement-levels',10,'Execution can use a fixed policy, learning can retain an improved policy, and a changed collection or update rule requires a later matched comparison to establish better learning.')

(OUT/'figures.json').write_text(json.dumps({'schemaVersion':1,'generator':'tools/render_basics_diagrams.py',
    'matplotlib':matplotlib.__version__,'kind':'authored technical diagrams with illustrative data',
    'figures':records},indent=2)+'\n')
print('Rendered',len(records),'diagrams;',sum(r['bytes'] for r in records),'bytes total')
