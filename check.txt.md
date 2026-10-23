# check.txt
## Description
This text file lists landmarks and overlaps/limbs output by [residuals](residuals) for landmarks whose linear residual is greater than the user-specified limit.

**check.txt** is output by [residuals](residuals) for any landmark whose linear residual is greater than PLIM 2, the second [residuals](residuals) argument. **check.txt** contains every overlapping landmark and limb listed in the suspect landmark's LMKFILE. 

The accompanying [veto.txt](veto.txt) file contains the [lithos](lithos) seed file for detaching the suspect landmark from all overlapping landmarks and limbs. You can use this to "veto" its influence on overlapping landmarks.

Here is a sample **check.txt** file:
```
EE0001   <- landmark with residual standard deviation greater than user-specified limit
EE0005   <- overlapping landmark
EE0001   <- landmark with residual standard deviation greater than user-specified limit
EE0006   <- overlapping landmark
EE0001   <- landmark with residual standard deviation greater than user-specified limit
EE0009   <- overlapping landmark
END
```

----------

*(Compiled by DL)*

CategoryFiles  CategoryOutputFiles
