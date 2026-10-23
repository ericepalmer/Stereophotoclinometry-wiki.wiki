[Test_Files](Test_Files)

# Overview
2.8 make_scriptA - Batch autoregister - Takes a list of images (make_script.in) and builds the scripts to add landmarks to each of them.  The base instruction file is make_scriptA.seed.

Output may be exact (diff)


# Input
make_scriptA.seed
```
y
.5
y
```

make_script.in (the list of files)
```
FC21A0014662    
FC21A0014663   
FC21A0014664  
FC21A0016638 
FC21A0016639
FC21A0016870
FC21A0023451
FC21A0023452    
FC21A0026849   
FC21A0026850 
```
# Output
Key change is large number of landmarks added to SUMFILES for each image, and the image added to those landmarks
{{{
}}}
