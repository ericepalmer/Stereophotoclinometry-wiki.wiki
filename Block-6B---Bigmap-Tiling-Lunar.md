# Block 6B - Bigmap Tiling Lunar
## Description
This block is used to tile the surface with high-resolution, bigmap-referenced landmarks.

## Procedure
For bigmaps with a Q less than 1000, use standard procedures [Block 6B - Bigmap Tiling v2](Block-6B---Bigmap-Tiling-v2)


For bigmaps with a Q greater than 1000, break up the bigmap into a larger number of bigmaps that are all less than Q=1000.


### Example
For Q=1100, make 5 IN files

Tile03m.IN
```
m
<center of ROI>
49 49
0.00338      1100   1.23400     1000
TIL03S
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
0
```


Tile03m01.IN
```
m
TIL03S <----- Reference the above map
550 550
0.00338      550   1.23400      1000
TIL031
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
0
```

Tile03m02.IN
```
m
TIL03S
1650 550
0.00338      550   1.23400      1000
TIL032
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
0
```


Etc...
