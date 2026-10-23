# iterateEval.sh
## Use example
After completing an iteration (e.g., [Block 5 - Iterate v2](Block-5---Iterate-v2)), run this script to get additional diagnostic information.
The [Support Tools](Support-Tools) need to be in your $PATH before running the following in the SPC directory you are working in.

```
  iterateEval.sh
```

## Outputs
The script prints useful information to the Terminal window, but also writes several files in the ./eval directory. These files are:
- evalOut.txt: contains what was printed to the Terminal window when you ran tileEval.sh, the number of nofit errors per LMK
- evalRedo.txt: contains the contents of redo.txt
