[Test_Files](Test_Files)

# Overview
6.11 Builds a shape model from maplets.  1.6M vectors is the maximum.

# Input
```

/usr/local/bin/densifyA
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
...
```


List of files:


-------------------- Bob notes



Describe do densify here.

makes a shape model

Starts with lower, then makes a higher resolution

Dumb to Q=32
Generate shape models 64, 128, 256, 512 (800 meters Vesta, 70cm for Bennu - 1.57Mill)
