This is a portion of commands for [lithos](lithos) that builds the topography (or find height).  It is useful to have this around so when you need to run it several times, you can just copy/paste.


### Build Topo Only
```
0
0
44


1
0
1
n
0
y

0
0
44
2
8                fill no data with shape slope
7
.01
1
6
y
y
2                condition with existing topo
.01
0                begin integration
.025
30
0
v
1
u

```




### Use to run overlaps also
```
0
0
44

1
0
1
n
0
y

0
0
44
2
8                fill no data with shape slope
7
.01
1
6
y
y
2                condition with existing topo
.01
0                begin integration
.025
30
0
v
1
u
1

o
r
y
1
o
r
n
3
n
1 3 5


i
r
n
n

```
