# Block 5 - Iterate V3
## Description
This block iterates a set of landmarks specified by the user, using the [lithosP](lithosP).


## Procedure
### Set-up
- Ensure make_scriptP.seed is linked to the script you want to run.  For starters, you can use one of the default ones.  If needed, you can craft something specific and place it in lsupport.

- Run make_lmrklist (Any landmark that is not in [LMRKLISTX.TXT](LMRKLISTX.TXT) will not be added to images!!!!)

```
  relink.sh scripts/Piterate1St.seed make_scriptP.seed 
  ls -l make_scriptP.seed >> notes
  MAKE_LMRKLISTX 

```


### Make List of Landmarks to Process
The list of landmarks  you want to process is taken from [make_script.in](make_script.in).  Typical options:
1. An entire set of landmarks (copy [LMRKLIST.TXT](LMRKLIST.TXT)) 
- Just the landmarks used to make a BIGMAP (copy over [USED_MAPS.TXT](USED_MAPS.TXT))
- Just the newest landmarks created (copy over[LMRKLIST1.TXT](LMRKLIST1.TXT) )

```
  /bin/cp LMRKLIST.TXT LIST.TXT
  duplicates 
  make_scriptP | tee run.sh
```


### Output TXT Status, Run the Batch Iteration
```
  ls -l make_scriptP.seed | tee -a notes
  echo "Running iteration at " `date` >> notes
  ls -l INIT_LITHOS.TXT
  ls -l LMRKLIST.TXT
  ls -l LMRKLISTX.TXT
  ls -l PICTLIST.TXT
  sh run.sh
```

### Monitor Progress
Typically, you use [find_nofitP](find_nofitP) to see the errors and progress.  Additionally, you can use [monitor](monitor) to control the start, stop, looping and notification of the iterations.
```
  ls -l *.INN *.OOT
  find_nofitP
```

### Evaluate Final Results
Use [find_nofit](find_nofit) to get [redo.txt](redo.txt), which is good to use for notes and tracking of the corrections tracking.  iterateEval.sh provides more detail on number of images have a problem (both correlation and overlaps).   Fix the errors to a point you have a stable solution.
```
  find_nofitP 
  cat redo.txt >> notes
  iterateEval.sh
```



### Finish the Block
Once errors have been removed, then you can finish the block.  If you want to rerun things with different parameters, then finish this block and start over.
```
  echo 8 | blockFinish far\
```

----------

*(Compiled by JRW)*
