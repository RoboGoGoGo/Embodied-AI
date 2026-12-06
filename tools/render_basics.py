"""Render original, static teaching illustrations. Standard library only."""
from pathlib import Path
from html import escape

OUT = Path(__file__).resolve().parents[1] / 'assets' / 'basics'
OUT.mkdir(parents=True, exist_ok=True)
BLUE, INK, GREEN, RED, GOLD = '#3478c4', '#20344f', '#258567', '#d76055', '#bd8427'


def text(x, y, value, size=28, color=INK, anchor='start'):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" text-anchor="{anchor}">{escape(value)}</text>'


def rect(x, y, w, h, fill='#fff', radius=18, stroke='#d5e1ed'):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{fill}" stroke="{stroke}" stroke-width="2"/>'


def line(x, y, a, b, color=BLUE, width=6, arrow=False):
    return f'<path d="M{x} {y}L{a} {b}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="round"'+(' marker-end="url(#arrow)"' if arrow else '')+'/>'


def circle(x, y, radius, fill=BLUE, stroke='none'):
    return f'<circle cx="{x}" cy="{y}" r="{radius}" fill="{fill}" stroke="{stroke}" stroke-width="3"/>'


def arm(x, y, scale=1, held=False):
    return f'<g transform="translate({x} {y}) scale({scale})">'+rect(-25, -30, 50, 45, INK, 6)+line(0, -30, 50, -135, INK, 23)+line(50, -135, 140, -75, '#b6cde4', 22)+circle(50, -135, 16)+circle(140, -75, 12)+line(140, -75, 140, -43, INK, 12)+line(121, -43, 159, -43, INK, 8)+line(121, -43, 121, -12, INK, 6)+line(159, -43, 159, -12, INK, 6)+(rect(127, -25, 26, 28, RED, 3) if held else '')+'</g>'


def rover(x, y, scale=1):
    return f'<g transform="translate({x} {y}) scale({scale})">'+rect(-70, -65, 140, 55, '#adc9e6', 12)+circle(-43, -8, 20, INK)+circle(43, -8, 20, INK)+rect(-10, -100, 30, 35, INK, 5)+circle(7, -85, 7, '#83c8e1')+'</g>'


def humanoid(x, y, scale=1):
    return f'<g transform="translate({x} {y}) scale({scale})">'+rect(-27, -190, 54, 44, '#adc9e6', 12)+rect(-37, -135, 74, 80, '#d8e6f4', 15)+line(-37, -118, -73, -72, INK, 14)+line(-73, -72, -60, -28, BLUE, 13)+line(37, -118, 73, -72, INK, 14)+line(73, -72, 60, -28, BLUE, 13)+line(-22, -52, -32, 0, INK, 17)+line(-32, 0, -27, 50, BLUE, 16)+line(22, -52, 32, 0, INK, 17)+line(32, 0, 27, 50, BLUE, 16)+line(-40, 55, -12, 55, INK, 13)+line(12, 55, 40, 55, INK, 13)+circle(-10, -170, 5, INK)+circle(10, -170, 5, INK)+'</g>'


def dog(x, y, scale=1):
    s=f'<g transform="translate({x} {y}) scale({scale})">'+rect(-80, -120, 160, 60, '#c5d9ed', 12)+rect(65, -135, 40, 43, INK, 7)
    for a,b in ((-62,-78),(-33,-20),(36,20),(65,83)):
        s+=line(a,-65,b,-20,INK,12)+line(b,-20,a+8,28,BLUE,11)+circle(b,-20,8)
    return s+'</g>'


def image(name, title, description, content, height=700):
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="{height}" viewBox="0 0 1280 {height}" role="img" aria-labelledby="title desc"><title id="title">{escape(title)}</title><desc id="desc">{escape(description)}</desc><defs><marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0 0L10 5L0 10Z" fill="{BLUE}"/></marker></defs><style>text{{font-family:DejaVu Sans,Arial,sans-serif}}path,rect,circle{{vector-effect:non-scaling-stroke}}</style>{rect(1,1,1278,height-2,'#f5f8fc',24)}{text(42,58,title,34)}{content}{text(42,height-25,'ROBOGOGOGO · EMBODIED AI BASICS · CONCEPT ILLUSTRATION',17,'#637b95')}</svg>'''
    (OUT / (name+'.svg')).write_text(svg+'\n')

# 1. The robot's decision loop, with a real-world example beside it.
s=''
for x,y,label,detail in [(55,110,'Observe','Camera sees a block'),(680,110,'Decide','Choose a movement'),(680,370,'Act','Motor moves the hand'),(55,370,'World changes','Block is closer')]:
    s+=rect(x,y,545,185)+text(x+28,y+47,label,32)+text(x+28,y+92,detail,26)
s+=line(610,200,665,200,arrow=True)+line(950,305,950,355,arrow=True)+line(665,460,615,460,arrow=True)+line(315,355,315,305,arrow=True)
s+=text(72,250,'An observation is information, not the whole world.',22,'#637b95')+text(705,250,'A policy is the rule that chooses the action.',22,'#637b95')+text(705,510,'A command does not guarantee its outcome.',22,'#637b95')+text(72,510,'Sense again before choosing the next action.',22,'#637b95')
image('01-feedback-loop','A robot acts through a loop','Four stages connect observation, decision, action and a changed world, then return to a fresh observation.',s,620)

# 2. Sensor atlas: recognizable schematic components and plain-language readings.
s=''
cards=[('Camera','Light → image','Color and visible surfaces'),('Depth / range','Distance → measurement','Geometry along measured rays'),('Touch / force','Contact → measurement','Pressure or force at the sensor'),('Joint encoder','Rotation → joint reading','Angle of a robot joint'),('IMU','Motion → inertial reading','Acceleration and angular rate'),('Microphone','Sound → audio signal','Sounds reaching the microphone')]
for i,(title,measurement,detail) in enumerate(cards):
    x=35+(i%3)*415;y=95+(i//3)*290
    s+=rect(x,y,390,265)+text(x+22,y+40,title,29)
    a=x+195;b=y+116
    if i==0:s+=rect(a-60,b-35,120,65,INK,8)+circle(a,b,22,'#c7e4f6')+circle(a,b,12,BLUE)+line(a+70,b,a+120,b-33,'#8ab9e2',3)+line(a+70,b,a+120,b+33,'#8ab9e2',3)
    elif i==1:
        s+=rect(a-60,b-20,70,45,INK,8)+circle(a-38,b,9,'#95d0e6')+circle(a-12,b,9,'#95d0e6')
        for k in (30,60,90):s+=f'<path d="M{a+k} {b-28}Q{a+k+25} {b} {a+k} {b+28}" fill="none" stroke="{BLUE}" stroke-width="4"/>'
    elif i==2:s+=line(a-45,b-35,a-45,b+20,INK,9)+line(a+45,b-35,a+45,b+20,INK,9)+rect(a-25,b-12,50,45,RED,4)+line(a-75,b,a-54,b,BLUE,5,True)+line(a+75,b,a+54,b,BLUE,5,True)
    elif i==3:s+=circle(a,b,44,'#e0ecf8',BLUE)+circle(a,b,10,INK)+line(a,b,a+22,b-30,BLUE,7)+text(a-66,b+8,'0',22)+text(a+50,b+8,'θ',28)
    elif i==4:s+=rect(a-35,b-25,70,55,'#accde4',8)+line(a,b,a+85,b,BLUE,4,True)+line(a,b,a,b-47,BLUE,4,True)+line(a,b,a-55,b+38,BLUE,4,True)
    else:s+=rect(a-15,b-42,30,65,INK,15)+f'<path d="M{a-30} {b}Q{a-30} {b+45} {a} {b+45}Q{a+30} {b+45} {a+30} {b}" fill="none" stroke="{BLUE}" stroke-width="5"/>'+line(a,b+45,a,b+62,INK,5)
    s+=text(x+22,y+204,measurement,24)+text(x+22,y+238,detail,19,'#637b95')
image('02-sensor-atlas','Sensors measure different parts of the world','Six original sensor sketches distinguish images, distance, contact, joint angle, inertial motion and sound. None alone reveals the entire world state.',s,735)

# 3. Four bodies that share a loop, with different movement constraints.
s=''
for x,y,title,detail,kind in [(40,95,'Robot arm','Reaches through its joints','arm'),(660,95,'Wheeled robot','Rolls and turns on a surface','rover'),(40,390,'Quadruped','Balances on four legs','dog'),(660,390,'Humanoid','Coordinates arms, legs and balance','human')]:
    s+=rect(x,y,580,275)+text(x+25,y+42,title,30)+text(x+25,y+244,detail,23,'#637b95')
    s+= {'arm':lambda:arm(x+210,y+195,.9),'rover':lambda:rover(x+295,y+180,1.1),'dog':lambda:dog(x+290,y+180,.9),'human':lambda:humanoid(x+290,y+175,.48)}[kind]()
image('03-robot-bodies','Different bodies, different possible actions','A fixed arm, wheeled robot, four-legged robot and humanoid are schematic examples, not specific hardware models.',s,725)

# 4. A missing recovery example.
s=''
for x,title,offset,detail in [(45,'Teacher example',0,'Centered block → close'),(460,'New situation',-55,'Shifted block → correction needed'),(875,'Recovery example',-55,'Shift toward block → then close')]:
    s+=rect(x,110,360,450)+text(x+20,160,title,28)
    a=x+180;s+=line(a-40,240,a-40,340,INK,10)+line(a+40,240,a+40,340,INK,10)+line(a-40,240,a+40,240,INK,10)+rect(a-25+offset,310,50,55,RED,4)+line(x+25,405,x+330,405,'#b4c5d9',3)
    if offset and x>800:s+=line(a,280,a-52,280,BLUE,5,True)
    s+=text(x+20,477,detail,20)+text(x+20,520,'One situation does not cover all starts.',18,'#637b95')
image('04-example-coverage','Examples teach the situations they cover','A centered grasp demonstration does not specify a correction for a displaced object. A recovery example supplies additional information.',s,625)

# 5. Reward is not the same measurement as completion.
s=''
for x,title,held,subtitle in [(45,'Close to the goal',True,'The hand is near. The object is still held.'),(655,'Task complete',False,'Object supported in tray. Hand released.')]:
    s+=rect(x,110,580,450)+text(x+25,160,title,31)+rect(x+290,372,180,50,'#d5e6fa',8)+line(x+40,430,x+535,430,'#adc2d9',4)
    s+=arm(x+235,290,1,True) if held else arm(x+100,330,1,False)
    if not held:s+=rect(x+350,322,50,50,RED,4)
    s+=text(x+25,495,subtitle,22)+text(x+25,532,'Check the object, support and release.',21,'#637b95')
image('05-reward-and-goal','A high reward can miss the real goal','Being close to a tray can receive a proximity reward without completing supported placement. Reward and task success are distinct measurements.',s,625)

# 6. A prediction needs another measurement.
s=rect(40,110,1200,205)+text(70,155,'Model prediction: 20 cm per move',30)+rect(40,345,1200,230)+text(70,390,'Observed response: 14 cm per move',30)
for y,gain,color in [(245,20,BLUE),(480,14,GREEN)]:
    s+=line(125,y,1100,y,'#afc1d6',3)
    for i in range(4):
        xx=125+i*gain*14;s+=circle(xx,y,10,color)+text(xx,y+43,str(i*gain)+' cm',24,color,'middle')
    s+=line(965,y-36,965,y+16,RED,4)
s+=text(1000,230,'60 cm goal',23,RED)+text(755,550,'After 3 moves: 18 cm still to go',25,GREEN)
image('06-prediction-and-observation','Prediction and observation can disagree','Three commands predict 60 centimetres at 20 centimetres each, but cover only 42 centimetres at 14 centimetres each.',s,635)

# 7. Words refer to world-state relations.
s=rect(45,100,1190,90,'#e7effa')+text(640,156,'“Put the red block in the blue tray.”',36,INK,'middle')+rect(45,225,1190,315)
s+=rect(200,340,80,80,RED,8)+rect(430,340,80,80,GREEN,8)+rect(830,320,220,120,'#c8dffc',10,BLUE)+f'<path d="M300 335Q550 235 800 335" fill="none" stroke="{BLUE}" stroke-width="7" marker-end="url(#arrow)"/>'+text(240,475,'Target object',25,INK,'middle')+text(470,475,'Distractor',25,INK,'middle')+text(940,475,'Destination',25,INK,'middle')+text(640,600,'Completion is a relation: red block supported inside blue tray.',28,INK,'middle')
image('07-language-grounding','An instruction must connect to objects and a goal','An instruction selects a red target rather than a green distractor, a blue destination and a final placement relation.',s,675)

# 8. Authored counts, not experimental evidence.
s=''
for x,title,passes,summary in [(45,'Familiar condition',4,'4 / 4 successes'),(655,'Changed condition',1,'1 / 4 successes')]:
    s+=rect(x,110,580,390)+text(x+25,166,title,31)
    for i in range(4):s+=circle(x+90+i*130,280,39,GREEN if i<passes else '#e6b2ab')+text(x+90+i*130,292,'✓' if i<passes else '×',36,'#fff','middle')
    s+=text(x+290,420,summary,33,INK,'middle')
s+=text(640,570,'Pooled: 5 / 8 = 62.5% · the average hides the difference.',28,INK,'middle')+text(640,612,'Illustrative counts, not measured robot results.',23,'#637b95','middle')
image('08-evaluation-conditions','An average can hide a failed condition','Invented example counts show four of four successes on a familiar condition and one of four on a changed condition.',s,675)

# 9. A goal can stay the same while an action changes.
s=rect(45,100,560,440)+rect(675,100,560,440)+text(325,155,'Fixed arm',32,INK,'middle')+text(955,155,'Mobile manipulator',32,INK,'middle')+arm(150,390,1,True)+rover(825,435,.9)+arm(825,365,.7,True)
s+=rect(420,370,100,50,'#c8dffc',8)+rect(1050,370,100,50,'#c8dffc',8)+line(640,220,640,400,'#a6bdd7',3)+text(325,490,'Reach in a fixed base frame',24,INK,'middle')+text(955,490,'Drive, localize, then reach',24,INK,'middle')+text(640,605,'Same goal: place the block. Different interfaces and constraints.',27,INK,'middle')
image('09-transfer-and-bodies','The goal can transfer before the motor command does','A stationary arm and a mobile manipulator may share a placement goal but require different actions and coordinate transformations.',s,675)

# 10. Distinguish retained policy from procedure.
s=''
for y,title,labels in [(110,'Improve a policy',['Experience','Update action rule','Better decision']),(365,'Study a learning procedure',['Choose experience','Fit a candidate','Test on later tasks'])]:
    s+=text(50,y+27,title,31)
    for i,label in enumerate(labels):
        x=45+i*415;s+=rect(x,y+55,365,120)+text(x+182,y+125,label,25,INK,'middle')
        if i<2:s+=line(x+375,y+115,x+405,y+115,BLUE,4,True)
s+=text(640,625,'Ask what changed, what was retained and what helped later.',27,INK,'middle')
image('10-policy-and-procedure','A better policy and a better learning method are different claims','One row updates a policy from experience; a second studies how experience is selected and whether the method helps on later tasks.',s,690)
print('Rendered 10 original Basics concept illustrations.')
