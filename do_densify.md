[Test_Files](Test_Files)

# Overview
6.1 Builds a shape model from maplets.  1.6M vectors is the maximum.

# Input
```

/usr/local/bin/densify
~/Planets/Real/Shaper/densify.e
SHAPEFILES/dumbshape.txt
2, 30, 1.8675743
SHAPEFILES/SHAPE.TXT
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
1
1
1
1
1
1
1
0
```

# Log
```
/usr/local/bin/densify
SHAPEFILES/dumbshape.txt
2, 30, 1.8675743
SHAPEFILES/SHAPE.TXT
....
 Slope averaged model done

 0. end iteration
 1. more iteration
 2. change weight
1
           1
           2
           3
           4
           5
           6
           7
           8
           9
          10
          11
          12
          13
          14
          15
          16
          17
          18
          19
          20

 Slope averaged model done

 0. end iteration
 1. more iteration
 2. change weight
0

```


# Output
```
         256
   225.70790   -35.32206   136.80822
   225.23278   -36.15930   137.16828
   224.73903   -36.99418   137.50860
   224.29175   -37.83810   137.89587
   223.89395   -38.68332   138.33603
   223.48228   -39.53674   138.77932
   223.10255   -40.39135   139.25713
   222.65118   -41.23572   139.66637
   222.05984   -42.06007   139.92736
...
```


List of files:


-------------------- Bob notes



Describe do densify here.

makes a shape model

Starts with lower, then makes a higher resolution

Dumb to Q=32
Generate shape models 64, 128, 256, 512 (800 meters Vesta, 70cm for Bennu - 1.57Mill)
