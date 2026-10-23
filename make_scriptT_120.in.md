Definition needed for the program [make_scriptT](make_scriptT).  This will tile at 120cm over the entire surface, to include the poles.  If there is insufficient imagery over the poles (such as during approach), those landmarks will be deleted.  Track which landmarks are deleted, so you can add them when more polar imagery is available.

For deconfliction, we name this file 
```
scripts/make_scriptT_120.in
```

Then for using it, we create a symbolic link in the main working directory that points to it.  This makes it easy to track exactly which file was used when.  

```
rm make_scriptT.in
ln -s scripts/make_scriptT_120.in make_scriptT.in
ls -l make_scriptT.in
```


```
LATLON
SCRIPTS/XXX120.SEED
-90,    000
-70,    000
-70,    030
-70,    060
-70,    090
-70,    120
-70,    150
-70,    180
-70,    210
-70,    240
-70,    270
-70,    300
-70,    330
-50,    000
-50,    020
-50,    040
-50,    060
-50,    080
-50,    100
-50,    120
-50,    140
-50,    160
-50,    180
-50,    200
-50,    220
-50,    240
-50,    260
-50,    280
-50,    300
-50,    320
-50,    340
-30,    000
-30,    020
-30,    040
-30,    060
-30,    080
-30,    100
-30,    120
-30,    140
-30,    160
-30,    180
-30,    200
-30,    220
-30,    240
-30,    260
-30,    280
-30,    300
-30,    320
-30,    340
-10,    000
-10,    020
-10,    040
-10,    060
-10,    080
-10,    100
-10,    120
-10,    140
-10,    160
-10,    180
-10,    200
-10,    220
-10,    240
-10,    260
-10,    280
-10,    300
-10,    320
-10,    340
10,    000
10,    020
10,    040
10,    060
10,    080
10,    100
10,    120
10,    140
10,    160
10,    180
10,    200
10,    220
10,    240
10,    260
10,    280
10,    300
10,    320
10,    340
30,    000
30,    020
30,    040
30,    060
30,    080
30,    100
30,    120
30,    140
30,    160
30,    180
30,    200
30,    220
30,    240
30,    260
30,    280
30,    300
30,    320
30,    340
50,    000
50,    020
50,    040
50,    060
50,    080
50,    100
50,    120
50,    140
50,    160
50,    180
50,    200
50,    220
50,    240
50,    260
50,    280
50,    300
50,    320
50,    340
70,    000
70,    030
70,    060
70,    090
70,    120
70,    150
70,    180
70,    210
70,    240
70,    270
70,    300
70,    330
END
```
