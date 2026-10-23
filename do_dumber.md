[Test_Files](Test_Files)

# Overview
6.2 Reduces the resolution of the shape model.  The "m" factor that the shape model is reduced. Must be whole numbers.

This will take the current shape model and reduces the resolution.

# Input
```

/usr/local/bin/dumber
SHAPEFILES/SHAPE.TXT
SHAPEFILES/dumbshape.txt
16
y
```

# Log
```
 ~/Dropbox/src/spocCurr/bin/dumber 
 Input infile
SHAPEFILES/SHAPE.TXT
 Input outfile
SHAPEFILES/dumbshape.txt
 Input m (2,4,8 ...)
16
 Trim albedo? (y/n)
y
```


# Output
dumbshape.txt
```
         32
   225.72947   -35.32442   136.83105              
   224.73659   -36.99420   137.50602              
   223.88144   -38.68271   138.32260              
   223.14091   -40.39474   139.29738              
   222.06828   -42.06200   139.93643              
...
```


List of files:


-------------------- Bob notes

Describe do dumber here.

Changes resolution down.

Map in, map out, factor
