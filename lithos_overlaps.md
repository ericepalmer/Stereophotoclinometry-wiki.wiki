[Test_Files](Test_Files)

# Overview
4.17 Lithos, overlaps
- Create a new landmark
- Find images
- Look for overlaps

Output should be exact


# Input
```
c
TEST02
l
10.43 169.12
.025, 49
i
TEST02
y
.5
n
B
n
DJ0608
N
2
u
1
o
TEST02
y
1
q
```

# Output
LMKFILES/TEST02.LMK
```
TEST02   T
      49   0.0250000                                           SIZE, SCALE(KM)
        -1        -1        -1        -1                       HORIZON
    0.1250000000D-01    0.0000000000D+00                       SIGKM, RMSLMK
   -0.2584462174D+03   -0.4967670869D+02    0.4843653475D+02   VLM
   -0.3275700651D+00   -0.6361619462D-01   -0.9426827845D+00   UX
    0.1678155962D+00   -0.9857842073D+00    0.8211112307D-02   UY
   -0.9298041612D+00   -0.1555071589D+00    0.3335891866D+00   UZ
    0.2500000000D-01    0.2500000000D-01    0.2500000000D-01   SIGMA_LMK
PICTURES
FC21A0003041    565.80    190.35
...
MAP OVERLAPS
DJ0608        21.561      18.010       0.731
DJ0609        21.484     -44.204       0.739
EJ1193       -41.235      18.105      -1.632
TEST01        -0.346      13.958      -1.658
LIMB FITS
END FILE
```
