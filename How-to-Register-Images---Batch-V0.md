# How to Register Images - Batch V0
## Description
This block batch registers images contained in lsupport/PICTLIST.TXT.

## Assumptions
- You have invoked a Bourne-Again Shell (bash) on ormacsrv1.lpl.arizona.edu
- You are a member of the group OREX\spc
- You have set up a skeleton directory in the following format:
```
 /SPC_Test/F3G-Nav/
                   ORex/
                            DATA/
                   base/
                            IMAGEFILES/
                            SHAPEFILES/
                   lsupport/
                   orig/
                   results/
                   test/
```
 (./) Need to figure out how we will refer to these (block number? name?) and if they should be links. 
- You have completed the processing steps in How to Test Directory Set-Up - ORIG
- You have populated the orig/ dircteory with test-specific images following the steps in:
 - How to Ingest Images - Test-Specific
 - How to How to ?????????
- You have populated lsupport/PICTLIST-forRegistering.TXT with the correct subset of images to register 


## User inputs
- **testID** - Name of the F3 test directory (for example, 'F3E-Limbs')
- **subTestID (if required)** - Identifier for sub-test work (for example, 'F3G1')
- **dirID** - Name of sub-directory in which to work (e.g. 'orig', or 'test')
- **blockID** - User-specified identifier for typescript textfile name (for example, 'Block-03-01-Register-Images-F3G-GenericImages')

## Procedure
### 1. Initial inputs
```
testID=F3G-Nav
subTestID=F3G7
dirID=test
blockID=Block-03-01-Register-Images-${subTestID}-Images
```

### 2. Set-up
```
cd /SPC_Test/$testID/$dirID/
script
date
pwd
ls -l
```

### 3. Set-up batch register files
```
cp lsupport/PICTLIST-forRegistering.TXT make_script.in
cat make_script.in
cp scripts/make_scriptR.SEED make_scriptR.seed
cat make_scriptR.seed
make_scriptR
ls -l
```


### 4. Batch register images
```
register -v
nohup sh run_script.b &
```

### 5. Monitor progress
```
ls -l *.INN *.OOT
```

### 6. Check results
 (./) how to handle variance within?  Needed?
```
sh support/logEvalP.sh 
cat logResults.txt 
cat lowImg.txt
cat redo.txt
convert TESTFILES/*.pgm TESTFILES/*.jpg
open TESTFILES/*.jpg
cp TESTFILES/*.jpg ~/send
```

### 7. Fix unregistered images
```
.......
```

### 8. Clean directory
```
sh rem_script.b
rm TESTFILES/*
rm nohup.out
```

### 9. Complete procedure
```
exit
if [ ! -d /SPC_Test/$testID/log ]; then
  mkdir /SPC_Test/$testID/log
fi
mv typescript /SPC_Test/$testID/log/log-typescript-${blockID}

```

----------

*(Compiled by DL)*
