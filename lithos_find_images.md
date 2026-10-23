[Test_Files](Test_Files)



# Overview
Input (select) the landmark, then use it to find images

Output should be exact


# Input
```
i
TEST01
y
.5
n
u
0
q
```

# Output
```
grep TEST01 SUMFILES/*
```

```
TEST01   F
      49   0.0240000                                           SIZE, SCALE(KM)
        -1        -1        -1        -1                       HORIZON
    0.1200000000D-01    0.0000000000D+00                       SIGKM, RMSLMK
    0.1832616365D+03   -0.1832616235D+03    0.6944228870D+02   VLM
    0.1553929810D+00   -0.1553536462D+00   -0.9755604882D+00   UX
    0.7026854014D+00    0.7114993573D+00   -0.1375250648D-02   UY
    0.6943243105D+00   -0.6852984089D+00    0.2197267454D+00   UZ
    0.2500000000D-01    0.2500000000D-01    0.2500000000D-01   SIGMA_LMK
PICTURES
FC11A0001225     15.50     52.35
.......
```
