[Test_Files](Test_Files)

# Overview
Deletes the landmark, 'TEST01'

All references to TEST01 should be gone

# Input
```
d
TEST01
1
y
q
```

# Output
```
 ls LMKFILES/TEST01.*
ls: No match.

 ls MAPFILES/TEST01.MAP
ls: MAPFILES/TEST01.MAP: No such file or directory

 grep TEST01 SUMFILES/*

```
