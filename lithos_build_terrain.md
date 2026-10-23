[Test_Files](Test_Files)

# Overview
Makes a good template and builds terrain from it.

Output may be exact (diff)


# Input
```
i
TEST01
n
n
0
a
0
0
300
2
8
2
.01
1
0
.025
100
0
u
1
v
1
u
1
```

# Output
Visual check - 
```
/usr/local/bin/bigmap < ../support/REFMAP.IN
/usr/local/bin/showmap
REFMAP
display REFMAP.pgm
```

![](files/lithos_build_terrain/big-with-one.jpg)

List of files:
