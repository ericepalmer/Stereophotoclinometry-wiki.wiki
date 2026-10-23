# rem_done
| Category B | Version 3.0 |
| --- | --- |

## Description
This program's main purpose is to allow you to stop a parallel [lithosP](lithosP) process and find out which landmarks in [make_script.in](make_script.in) have yet to be worked on. You should run **rem_done** if SPC crashes during a parallel process.

### Input Files
- [make_script.in](make_script.in) - Script for processing
- balzyWalzy.txt - List of landmarks processed (can be called anything)
- flyingMonkies.txt - List of landmarks not processed (can be called anything)

### Output
- None, just stops the process.

## Using rem_done
### 1. Determine which landmarks have been processed.
  In the working directory that contains .OOT and .INN files, enter this command line:
{{{ 
ls -1 *.OOT | cut -c -6 > balzyWalzy.txt
}}} 
  This puts all the .OOT filenames into the text file **balzyWalzy.txt** in the form of a column without the .OOT extension.

  /!\ You must add 'END' as the last row of this text file.

### 2. Create a text file listing landmarks that have been processed and call it 'done.txt'.
  Put the landmarks without an .OOT file (those not listed in Step 1) into the text file **flyingMonkies.txt** in the form of a column. 

  /!\ You must add 'END' as the last row of this text file.

```
 INPUT INFILE
make_script.in
 INPUT DONEFILE
done.txt
 INPUT OUTFILE
FlyingMonkies.txt
```



-----------

*(Compiled by KD)*
