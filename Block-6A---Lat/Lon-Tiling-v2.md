# Block 6A - Lat/Lon Tiling V2
## Description
This block is used to tile the surface when you have specific latitude/longitude values you wish to use.


## Procedure
### Set Up
Define the following:
- [make_scriptT.in](make_scriptT.in) - This contains the script path and the lat/lon positions that [make_scriptT](make_scriptT) will use to make the INN files. We use a symbolic link to ensure we can have trackable versions.
- script file - This file, defined in the top line of [make_scriptT.in](make_scriptT.in) has the list of commands for [make_scriptT](make_scriptT) will fold into the INN files for [lithos](lithos) to use to build the landmarks.  


```
  relink.sh support/<whatever>.in make_scriptT.in | tee -a notes
  ls -l make_scriptT.in | tee -a notes
  tmp=`head -2 make_scriptT.in | tail -1`
  echo $tmp  | tee -a notes
  wc -l $tmp | tee -a notes
  rm -f TESTFILES*/*
  rm LMRKLIST1.TXT
```

### Build and Run Script
This will create a INN file for every lat/lon set in [make_scriptT.in](make_scriptT.in).  Warning, do not use for more than 999 new landmarks.  If you do, FORTRAN will make a script of rm ****.OOT and mess things up.

```
  make_scriptT
  echo "Starting run at " `date`  | tee -a notes
  nohup sh run_script.b
```


### Monitor progress
It takes about 5 minutes per landmark to generate.  SPC builds landmarks in the working directory, so you can use SPC tools (the web services) to see how things are progressing.  If you have to kill and restart the tiling, you need to comment out the lines in run_script.b or delete the landmarks from [LMRKLIST.TXT](LMRKLIST.TXT) and [LMKFILES](LMKFILES).
```
  ls *.INN | wc
  ls *.OOT | wc
  find_nofitT       # This displays if there were any problems
```


### Evaluate Progress
Once you are done, take a state of how things were left.  Fix the problem landmarks and keep track of the progress using notes.
```
  find_nofitT | tee fit   
  tileEval.sh
  grep "*" fit | tee -a notes           
  coverage
   0
   0 1
   n
```


### Finish the Block
Once errors have been removed, then you can finish the block.  You may choose to use iterations or residuals to identify other errors.  blockFinish will note which INN files resulted in un-generated landmarks (deleted).
```
  echo 6 | blockFinish far\
```
