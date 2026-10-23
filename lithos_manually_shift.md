[Test_Files](Test_Files)

# Overview
Shift an image manually

Output should be exact


# Input
```
i
TEST01
n
n
1
1
9
-5, +7
0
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
