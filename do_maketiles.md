[Test_Files](Test_Files)

# Overview
3.12 Builds the <sequence>.IN files used to make Z-maps (global coverage bigmap tiling)

Output may be exact (diff)


# Input
MAPLIST.TXT
- list of files
- name
- N/S
- two char for lat (A-Z) at 5 degree increments
- two char for lon (A-Z) at 5 degree increments
```
ZNAAAA
ZNAAAB
ZNAAAC
...
```

# Output
Large number of these
```
l
   20  -50
   0.06250       500   1.23400
ZN0410
1
.005
.025
1
1
1
1
1
1
1
0
```
