[Test_Files](Test_Files)

# Overview
Shift an image automatically

Output should be exact


# Input
```
i
TEST01
n
n
0
0
40
0
1
1
n
0
y
n
y
u
0
q
```

# Output
```
cd SUMFILES
grep TEST01 FC11A0001225.SUM 
TEST01     17.62     47.10  
```

```
cd LMKFILES
grep FC11A0001225
FC11A0001225     17.62     47.10  
```
