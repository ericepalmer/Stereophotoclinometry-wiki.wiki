[Test_Files](Test_Files)

# Overview
6.6 Regress is a new program that parses the SUMFILES and output's data to Kinetx's requested format.

# Input
```

/usr/local/bin/regress
```

# Log
```
regress
  FC11A0001225
  FC11A0001241
  FC11A0001257
  FC11A0001258
  FC11A0001259
  FC11A0001260
  FC11A0001261
  FC11A0001262
...
```


# Output
Creates a regres file for each image.

Files are created in the directory REGRESS_FILES

Example
```
REGRES FILE.  CREATED Thu May 22 09:12:51 2014
PARTIALS UNITS: PX/KM, PX/DEG

FC11A0001264                                                   IMAGE ID
:/sbin:/usr/local/bin:/opt/X11/b                               CAMERA ID
      -203                                                     SPACECRAFT ID
   2000004                                                     TARGET ID
LT+S                                                           ABCORR

2011 SEP 25 09:19:59.474                                       UTC
    0.3702144657D+09                                           ET SEC PAST J2000

  1024  1024                                                   NPX, NLN
    0.1500664383D+03    0.5125000000D+03    0.5125000000D+03   MMFL, CTR
  71.42860   0.00000   0.00000   0.00337 -71.44111   0.00000   K-MATRIX

   -0.7206749899D+00    0.2864802235D+00    0.6313134249D+00   ROW 1 TITV MATRIX
    0.6094546227D+00   -0.1722449567D+00    0.7738841889D+00   ROW 2 TITV MATRIX
    0.3304430690D+00    0.9424758652D+00   -0.5046406414D-01   ROW 3 TITV MATRIX

   -0.8452602339D+00    0.2610366503D+00    0.4662563718D+00   ROW 1 TPMI MATRIX
   -0.5138350549D+00   -0.6365414965D+00   -0.5751421212D+00   ROW 2 TPMI MATRIX
    0.1466583559D+00   -0.7257236323D+00    0.6721729957D+00   ROW 3 TPMI MATRIX

LITHOS SOLUTION:

    0.1747647301D+03   -0.3989675266D+03   -0.8346640506D+03   SC - OBJ VECTOR
   -0.7052961399D+02   -0.7187798078D+02   -0.4761180436D+02   CAMERA RA, DC, TW
    0.7844620171D-03                                           S/C POSITION SIG
    0.2149166282D-03                                           PNT SIGMA (DEG)
    0.3814359365D-02                                           TWIST SIGMA (DEG)

NOMINAL STATE:

    0.1748223389D+03   -0.3989566079D+03   -0.8346403176D+03   SC - OBJ VECTOR
   -0.7051535779D+02   -0.7188442835D+02   -0.4760294112D+02   CAMERA RA, DC, TW
   -0.8401117471D+00    0.4571686899D+00    0.2919058774D+00   SOLAR UNIT VECTOR

LANDMARKS:

  EC0026
    0.6881862122D+01   -0.2836675284D+03    0.3725021700D+01   BODY-FIXED VLM
    -79.610    771.370                                         PX, LN OBSERVED
    -80.740    772.652                                         PX, LN PREDICTED
   -0.1447037258D+02   -0.6467083686D+01                       dpx/dW1, dln/dW1
    0.5469888622D+01   -0.1407555707D+02                       dpx/dW2, dln/dW2
   -0.4197976281D+01    0.4044001609D+01                       dpx/dW3, dln/dW3
    0.4736928229D+02    0.4902761589D+02                       dpx/dRA, dln/dRA
    0.1267760337D+03   -0.1384655833D+03                       dpx/dDC, dln/dDC
   -0.4547471104D+01   -0.1034087586D+02                       dpx/dTW, dln/dTW
........
```



-------------------- Bob notes

Regress inputs to mirage.
Parses sumfiles as inputs to mirage.

It's just an interface.
