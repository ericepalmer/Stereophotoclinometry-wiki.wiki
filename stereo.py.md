# Stereo Angle Script
### By TC
```

Header='''
'''



import math
import sys

version = '2.2'

opt = sys.argv
efile = 'stereo.txt'

if len(opt) == 1:
    file = 'LMRKLIST.TXT'
elif len(opt) == 2 and opt[1][0] != '-':
    file = opt[1]
else:
    if opt[1][0] == '-':
        if opt[1][1] == 'v':
            sys.exit('Version: '+version)
        elif opt[1][1] == 'h':
            sys.exit(Header)
        elif opt[1][1] == 'o':
            efile=opt[2]
            if len(opt) == 3:
                file = 'LMRKLIST.TXT'
            else:
                file = opt[3]

print('Stereo.py version: '+version)
print('List of landmarks used: '+file)
print('Output file: '+efile)


def RNGTXT(p1,p2,text):
    l1 = text.find(p1)
    l2 = text.find(p2)
    rangeText = text[l1+len(p1):l2]

    return rangeText

def VDOT(v1,v2):
    a = [x*y for x,y in zip(v1,v2)]
    vdot = sum(a)

    return vdot

def FXFLT(v):
    return min(1,max(v,-1))


f = open(file,'r')
all = f.read()
f.close()
    
p2 = 'END'
l2 = all.find(p2)

if l2 == -1:
    list = all.splitlines()
else:    
    list = all[0:l2]
    list = list.splitlines()

mapfile = 'MAPINFO.TXT'
h = open(mapfile,'r')
maps = h.readlines()
h.close()

cnt1 = 0

lines = [0 for i in list]
allpics = []
maxSCST = []
avgSCST = []
maxSUNST = []
avgSUNST = []

print('Working on:')
for i in list:
    print(i+' '+str(cnt1+1)+' out of '+str(len(list)))

    cnt2 = 0

    lines[cnt1] = [x for x in maps if x[0:6] == i]

    lmkfile = 'LMKFILES/'+i+'.LMK'
    g = open(lmkfile,'r')
    text = g.read()
    g.close()

    imlist = RNGTXT('PICTURES','MAP',text)
    imlist = imlist.split()
    pictures = [i for i in imlist if len(i) == 12]
    allpics.append(len(pictures))

    vlm = RNGTXT('RMSLMK','VLM',text)
    vlm = vlm.replace('D','E')
    vlm = vlm.split()
    vector = [float(i) for i in vlm]

    lmksc = [[0]*3 for _ in range(len(pictures))]
    lmksun = [[0]*3 for _ in range(len(pictures))]

    stereoSC = [[0]*len(pictures) for _ in range(len(pictures))]
    stereoSUN = [[0]*len(pictures) for _ in range(len(pictures))]

    for j in pictures:
        pictfile = 'SUMFILES/'+j+'.SUM'
        k = open(pictfile,"r")
        sumf = k.read()
        k.close()

        sc = RNGTXT('CTR','SCOBJ',sumf)
        sc = sc.replace('D','E')
        sc = sc.split()
        scobj = [float(i) for i in sc]

        sun = RNGTXT('CZ','SZ',sumf)
        sun = sun.replace('D','E')
        sun = sun.split()
        vsun = [float(i)*1.496e8 for i in sun]


        lmksc[cnt2] = [-(i+j) for i,j in zip(scobj,vector)]
        lmksun[cnt2] = [i-j for i,j in zip(vsun,vector)]

        cnt2 += 1

    for l in range(len(pictures)):
        for n in range(len(pictures)):
            vsq1 = [i**2 for i in lmksc[l]]
            vmag1 = sum(vsq1)**0.5

            vsq2 = [i**2 for i in lmksc[n]]
            vmag2 = sum(vsq2)**0.5

            den = vmag1*vmag2
            num = VDOT(lmksc[l],lmksc[n])
            v = FXFLT(float(num)/den)
            
            stereoSC[l][n] = math.degrees(math.acos(v))
            if l == n:
                stereoSC[l][n] = 0.0
           
            vsq1 = [i**2 for i in lmksun[l]]
            vmag1 = sum(vsq1)**0.5

            vsq2 = [i**2 for i in lmksun[n]]
            vmag2 = sum(vsq2)**0.5

            den = vmag1*vmag2
            num = VDOT(lmksun[l],lmksun[n])
            v = FXFLT(float(num)/den)
            
            stereoSUN[l][n] = math.degrees(math.acos(v))
            if l == n:
                stereoSUN[l][n] = 0.0

    if len(pictures) == 0:
        maxSCST.append("{0:.3f}".format(0))
        maxSUNST.append("{0:.3f}".format(0))
        
        avgSCST.append("{0:.3f}".format(0))
        avgSUNST.append("{0:.3f}".format(0))
    else:
        max1 = max(max(stereoSC))
        max1 = "{0:.3f}".format(max1)
        maxSCST.append(max1)

        max2 = max(max(stereoSUN))
        max2 = "{0:.3f}".format(max2)
        maxSUNST.append(max2)

        avg1 = float(sum([sum(i) for i in stereoSC]))/len(pictures)**2
        avg1 = "{0:.3f}".format(avg1)
        avgSCST.append(avg1)

        avg2 = float(sum([sum(i) for i in stereoSUN]))/len(pictures)**2
        avg2 = "{0:.3f}".format(avg2)
        avgSUNST.append(avg2)

    cnt1 += 1


LL = []

for i in range(len(list)):
    if lines[i] == []:
        LL.append(['N/A','N/A'])
    else:
        LL.append(str(lines[i]).split()[3:5])

d = open(efile,'w')
for m in range(len(list)):
    d.write(list[m]+'  '+LL[m][0]+'  '+LL[m][1]+'  '+str(allpics[m])+ \
            '  '+avgSCST[m]+' '+maxSCST[m]+'  '+avgSUNST[m]+' '+maxSUNST[m]+'\n')
d.close()

```
