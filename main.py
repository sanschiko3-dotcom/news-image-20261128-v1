import os
import struct
import zlib

# Original five-by-seven bitmap alphabet; each slash separates a scanline.
GLYPHS = {
'A':'01110/10001/10001/11111/10001/10001/10001','B':'11110/10001/10001/11110/10001/10001/11110','C':'01111/10000/10000/10000/10000/10000/01111','D':'11110/10001/10001/10001/10001/10001/11110','E':'11111/10000/10000/11110/10000/10000/11111','F':'11111/10000/10000/11110/10000/10000/10000','G':'01111/10000/10000/10111/10001/10001/01111','H':'10001/10001/10001/11111/10001/10001/10001','I':'11111/00100/00100/00100/00100/00100/11111','J':'00111/00010/00010/00010/10010/10010/01100','K':'10001/10010/10100/11000/10100/10010/10001','L':'10000/10000/10000/10000/10000/10000/11111','M':'10001/11011/10101/10101/10001/10001/10001','N':'10001/11001/10101/10011/10001/10001/10001','O':'01110/10001/10001/10001/10001/10001/01110','P':'11110/10001/10001/11110/10000/10000/10000','Q':'01110/10001/10001/10001/10101/10010/01101','R':'11110/10001/10001/11110/10100/10010/10001','S':'01111/10000/10000/01110/00001/00001/11110','T':'11111/00100/00100/00100/00100/00100/00100','U':'10001/10001/10001/10001/10001/10001/01110','V':'10001/10001/10001/10001/10001/01010/00100','W':'10001/10001/10001/10101/10101/10101/01010','X':'10001/10001/01010/00100/01010/10001/10001','Y':'10001/10001/01010/00100/00100/00100/00100','Z':'11111/00001/00010/00100/01000/10000/11111',
'0':'01110/10001/10011/10101/11001/10001/01110','1':'00100/01100/00100/00100/00100/00100/01110','2':'01110/10001/00001/00010/00100/01000/11111','3':'11110/00001/00001/01110/00001/00001/11110','4':'00010/00110/01010/10010/11111/00010/00010','5':'11111/10000/10000/11110/00001/00001/11110','6':'01110/10000/10000/11110/10001/10001/01110','7':'11111/00001/00010/00100/01000/01000/01000','8':'01110/10001/10001/01110/10001/10001/01110','9':'01110/10001/10001/01111/00001/00001/01110',
' ':'00000/00000/00000/00000/00000/00000/00000','.':'00000/00000/00000/00000/00000/00110/00110',',':'00000/00000/00000/00000/00110/00100/01000',':':'00000/00100/00100/00000/00100/00100/00000','-':'00000/00000/00000/11111/00000/00000/00000','/':'00001/00001/00010/00100/01000/10000/10000','+':'00000/00100/00100/11111/00100/00100/00000','%':'11001/11010/00100/00100/01000/10110/00110','$':'00100/01111/10100/01110/00101/11110/00100','(':'00010/00100/01000/01000/01000/00100/00010',')':'01000/00100/00010/00010/00010/00100/01000'}
W=H=1024
PAPER=(242,239,224); INK=(24,43,51); TEAL=(0,107,114); GOLD=(211,147,53); RED=(177,66,50); PALE=(218,228,218); WHITE=(255,252,240)
pix=bytearray(PAPER*(W*H))
def box(x,y,w,h,c):
    x0=max(0,int(x)); y0=max(0,int(y)); x1=min(W,int(x+w)); y1=min(H,int(y+h))
    if x1<=x0 or y1<=y0:return
    row=bytes(c)*(x1-x0)
    for yy in range(y0,y1):pix[(yy*W+x0)*3:(yy*W+x1)*3]=row

def text(x,y,s,c=INK,k=1):
    for ch in s.upper():
        rows=GLYPHS.get(ch,GLYPHS[' ']).split('/')
        for j,row in enumerate(rows):
            for i,b in enumerate(row):
                if b=='1':box(x+i*k,y+j*k,k,k,c)
        x+=6*k

def line(x0,y0,x1,y1,c=INK,width=1):
    dx=abs(x1-x0); sx=1 if x0<x1 else -1
    dy=-abs(y1-y0); sy=1 if y0<y1 else -1; err=dx+dy
    while True:
        box(x0,y0,width,width,c)
        if x0==x1 and y0==y1:break
        e=2*err
        if e>=dy:err+=dy;x0+=sx
        if e<=dx:err+=dx;y0+=sy

def path(points,c=INK,width=1):
    for i in range(len(points)-1):line(*points[i],*points[i+1],c,width)

def dot(x,y,r,c):
    for dy in range(-r,r+1):
        for dx in range(-r,r+1):
            if dx*dx+dy*dy<=r*r:box(x+dx,y+dy,1,1,c)

text(24,18,'THE WORLD / 28 NOV',INK,4)
text(26,57,'SATURDAY 28 NOVEMBER 2026',TEAL,2)
text(705,59,'42 BRIEFS / 11 REGIONS',INK,2)
box(24,82,976,2,INK)
text(26,93,'DATE CHECK: SATURDAY 28 NOVEMBER 2026',RED,2)
text(691,96,'ONE DAY. A PLANET IN FOCUS.',TEAL)
nums=[('10','KUNAR DEATHS'),('110','KUNAR INJURED'),('22','TAIWAN CONTESTS'),('12 YRS','VICTORIA SHIFT'),('$13.1BN','US ONLINE SALES'),('1,246','RUSSIA CLAIM')]
for i,(v,l) in enumerate(nums):
    x=24+i*164;box(x,117,156,50,INK);text(x+8,124,v,WHITE,2);text(x+8,151,l,(231,191,111))
text(24,180,'UTC / 28 NOV',TEAL)
line(128,183,1000,183,TEAL)
for x,label in [(150,'00:00'),(342,'06:00'),(534,'12:00'),(726,'18:00'),(950,'24:00')]:
    dot(x,183,3,RED);text(x-12,193,label)
text(25,207,'DAY SEQUENCE: ASIA BALLOTS / EUROPE REPORTS / AMERICAS MARKET RECAP. EVENT TIMES NOT PROVIDED.',INK)
# Three original drawn scenes, using only raster primitives.
for x in [24,354,684]:box(x,226,316,145,PALE)
# School and a fractured storage wall; no depiction of victims.
box(43,264,165,65,WHITE);path([(39,264),(124,237),(212,264)],TEAL,3)
for x in [54,92,168]:box(x,279,23,22,TEAL)
box(128,285,24,44,INK);box(226,277,76,52,(168,158,135))
path([(265,277),(252,290),(267,300),(254,314),(266,329)],RED,3)
for x,y in [(225,246),(245,234),(278,245)]:path([(x,y+12),(x+4,y),(x+12,y+9)],GOLD,2)
text(36,341,'KUNAR / 10 KILLED, 110 HURT',RED)
text(36,356,'SCHOOL BLAST / MOST VICTIMS CHILDREN')
# Ballot boxes and visible paper slips.
for x in [376,470,564]:
    box(x,278,70,49,TEAL);box(x-3,271,76,9,INK);box(x+18,271,34,3,WHITE)
    box(x+25,245,24,29,WHITE);path([(x+29,255),(x+35,261),(x+44,249)],RED,2)
text(366,341,'TAIWAN / KMT 11, DPP 10, IND 1',TEAL)
text(366,356,'LOCAL BALLOTS / 22 CONTESTS')
# Shopping bags, handles and labels.
for x,y,c in [(710,274,TEAL),(797,259,RED),(887,279,GOLD)]:
    box(x,y,70,57,c);path([(x+17,y),(x+17,y-18),(x+52,y-18),(x+52,y)],INK,3)
    text(x+20,y+20,'BF',WHITE,2)
text(696,341,'BLACK FRIDAY / $13.1BN ONLINE',RED)
text(696,356,'US SALES +11.1% / ADOBE VIA REUTERS')
# Equirectangular outline map, with a numbered regional key.
box(24,382,976,139,INK)
text(37,392,'WORLD DESK / EQUIRECTANGULAR LOCATOR',WHITE)
continents=[
    [(-168,70),(-151,72),(-140,68),(-130,70),(-118,72),(-100,72),(-82,65),(-60,52),(-70,45),(-82,43),(-81,28),(-90,30),(-97,24),(-88,16),(-79,9),(-88,12),(-105,22),(-116,31),(-124,42),(-128,54),(-140,60),(-154,58),(-168,65),(-168,70)],
    [(-81,12),(-70,10),(-60,7),(-50,0),(-35,-6),(-39,-18),(-48,-27),(-53,-36),(-62,-44),(-68,-55),(-73,-48),(-74,-32),(-79,-15),(-81,0),(-81,12)],
    [(-60,80),(-40,83),(-22,75),(-30,66),(-43,59),(-52,65),(-60,80)],
    [(-10,36),(-9,44),(0,49),(-5,58),(10,56),(20,70),(31,70),(28,60),(40,56),(60,69),(95,76),(130,70),(160,66),(170,58),(150,52),(140,38),(128,35),(121,22),(108,18),(104,2),(98,8),(90,22),(80,8),(73,20),(60,25),(51,13),(43,14),(35,32),(28,42),(20,40),(12,45),(8,38),(-10,36)],
    [(-17,28),(-6,36),(12,37),(25,32),(34,30),(43,12),(51,11),(43,0),(36,-8),(34,-22),(25,-34),(18,-35),(12,-24),(8,-6),(-2,4),(-13,5),(-17,15),(-17,28)],
    [(112,-22),(115,-13),(129,-14),(136,-11),(142,-18),(146,-18),(153,-28),(150,-37),(139,-39),(130,-32),(116,-34),(112,-22)],
    [(47,-13),(50,-17),(47,-25),(44,-24),(47,-13)]
]
def project(lon,lat):return (int(40+(lon+180)*1.5),int(418+(80-lat)*.57))
for poly in continents:path([project(a,b) for a,b in poly],(183,214,207),2)
locations=[(69,35),(121,24),(96,20),(74,20),(44,30),(13,50),(25,0),(-105,43),(-70,-20),(140,-30),(0,-48)]
# Offset the larger labels to keep the tightly grouped Asian markers readable.
label_offsets=[(-9,-27),(8,-15),(8,7),(-9,9),(-24,-5),(-20,-18),(8,-5),(8,-7),(8,-5),(8,-5),(8,-5)]
for i,(a,b) in enumerate(locations):
    x,y=project(a,b);dot(x,y,7,INK);dot(x,y,5,GOLD)
for i,(a,b) in enumerate(locations):
    x,y=project(a,b);dx,dy=label_offsets[i]
    label=str(i+1)
    box(x+dx-1,y+dy-1,len(label)*12,16,INK)
    text(x+dx,y+dy,label,WHITE,2)
regions=['CENTRAL ASIA','EAST ASIA','SOUTHEAST ASIA','SOUTH ASIA','MIDDLE EAST','EUROPE','AFRICA','NORTH AMERICA','SOUTH AMERICA','OCEANIA','MARKETS/GLOBAL']
for i,r in enumerate(regions):text(610+(i//6)*195,414+(i%6)*16,str(i+1)+' '+r,WHITE)
text(24,535,'GLOBAL INDEX',INK,2)
text(207,539,'42 DATED FACT BRIEFS / RELATED EVENTS HAVE SEPARATE FACTS',TEAL)
box(24,558,976,2,INK)
stories=[
(0,'KUNAR SCHOOL BLAST: 10 PEOPLE KILLED.'),(0,'ASADABAD: 110 INJURED IN THE BLAST.'),(0,'MINING DEPOT NEGLIGENCE CITED IN BLAST.'),
(1,'TAIWAN: KMT WINS 11 LOCAL CONTESTS.'),(1,'TAIWAN: DPP TAKES 10 OF 22 CONTESTS.'),(1,'TAIWAN: ONE INDEPENDENT WINS.'),(1,'TAIPEI: CHIANG WAN-AN RE-ELECTED, 53.7%.'),(1,'NUCLEAR VOTE: 7.43M YES; PASSES.'),(1,'NORTH KOREAN HACKERS: $6.3BN LAUNDERED.'),
(2,'MOE BYE WEDDING STRIKE: ABOUT 21 DEAD.'),(2,'MOE BYE: FIVE CHILDREN AMONG DEAD.'),(2,'SINBAUNGWE: 30+ DEAD IN THU STRIKE.'),(2,'MRAUK-U EVENING STRIKE: 10+ KILLED.'),
(3,'AFGHAN SCHOOL: MOST VICTIMS CHILDREN.'),(3,'KUNAR: SCHOOL BLAST IN ASADABAD.'),
(4,'GAZA: TWO MSF STAFF REPORTED KILLED.'),(4,'MSF: GAZA STAFF DEATH TOLL REACHES 17.'),(4,'SAUDI ARABIA: HOUTHI INTERCEPT REPORTED.'),
(5,'RUSSIA CLAIMS 1,246 DRONES DOWNED.'),(5,'UKRAINE: 9-10 CIVILIANS KILLED.'),(5,'GERMANY: EUR 556BN BUDGET, 317-260.'),(5,'SPAIN: SNAP ELECTION SET FOR 30 NOV.'),
(6,'KENYA: MACKENZIE GUILTY, 123 MURDERS.'),(6,'EL NINO FLOODING REPORTED IN ROUNDUP.'),
(7,'US: PACIFIC ARCHER REPORTED.'),(7,'CANADA: QUEBEC BAN UPHELD.'),(7,'US BLACK FRIDAY ONLINE SALES +11.1%.'),
(8,'PERU: VRAEM HELICOPTER CRASH KILLS 8.'),(8,'FALKLANDS: ITLOS REJECTS BID, 18-3.'),
(9,'VICTORIA: LIBERAL-NATIONAL LANDSLIDE.'),(9,'VICTORIA: 12 YEARS OF LABOR END.'),(9,'JESS WILSON, 36, IS 51ST PREMIER.'),(9,'WILSON: FIRST WOMAN ELECTED PREMIER.'),
(10,'US ONLINE BLACK FRIDAY: $13.1BN.'),(10,'S&P 500: +1.6% IN MARKET RECAP.'),(10,'S&P 500 CLOSE: 7,297.'),(10,'DOW GAINS 592 POINTS.'),(10,'DOW CLOSE: 50,775.'),(10,'BRENT: ABOUT $90.84 A BARREL.'),(10,'BITCOIN QUOTED AT $59,459.'),(10,'SEA LION DRILLING TO PROCEED.'),(10,'TAIWAN REFERENDUM TURNOUT: 62.79%.')]
assert len(stories)==42
for i,(r,fact) in enumerate(stories):
    col=i//14; row=i%14; x=24+col*330; y=570+row*27
    text(x,y,('%02d '%(i+1))+regions[r],TEAL)
    # Every dated brief retains one short factual statement.
    s='28 NOV: '+fact
    words=s.split(); lines=['']
    for word in words:
        if len(lines[-1])+len(word)+(1 if lines[-1] else 0)>52:lines.append(word)
        else:lines[-1]+= (' ' if lines[-1] else '')+word
    for j,t in enumerate(lines):text(x,y+10+j*8,t)
box(24,953,976,2,INK)
text(24,965,'SOURCES / AP, BBC, CNN, CNA, CEC, ABC, AFP, REUTERS, ADOBE, MSF, ITLOS.',INK)
text(24,979,'BASIS: SUPPLIED VERIFIED 28 NOV BRIEF. DATES ARE REPORT DATES; THU STRIKE IS RETROSPECTIVE.',INK)
text(24,993,'MARKETS ARE REPORTED SNAPSHOTS. RUSSIAN DRONE TOTAL IS AN UNVERIFIED CLAIM. MAP IS SCHEMATIC.',TEAL)

def chunk(kind,data):
    return struct.pack('>I',len(data))+kind+data+struct.pack('>I',zlib.crc32(kind+data)&0xffffffff)
raw=b''.join(b'\0'+bytes(pix[y*W*3:(y+1)*W*3]) for y in range(H))
png=b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',W,H,8,2,0,0,0))+chunk(b'IDAT',zlib.compress(raw,9))+chunk(b'IEND',b'')
with open(os.path.join(os.environ['MAKEFUN_OUTPUT_DIR'],'entry.png'),'wb') as out:out.write(png)
