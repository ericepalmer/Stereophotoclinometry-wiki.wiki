# PRUNE.TXT
## Description
**PRUNE.TXT** is output by [residuals](residuals). [residuals](residuals) checks the number of pictures containing each landmark listed in [LMRKLIST.TXT](LMRKLIST.TXT). If the number of pictures exceeds the limit PRNLM (default PRNLM=500), the landmark is listed to alert the user. You may set the variable PRNLM in [INIT_LITHOS.TXT](INIT_LITHOS.TXT) so that you are alerted at a different limit. 

- The default limit of 500
- The user-specified limit, PRNLM, as set in [INIT_LITHOS.TXT](INIT_LITHOS.TXT)

For example, the following line in [INIT_LITHOS.TXT](INIT_LITHOS.TXT) sets the limit at 100:
```
PRNLM=100              <- parameter in INIT_LITHOS.TXT
```

Here is a sample **PRUNE.TXT** file:
```
EE0001
EE0002
EE0003
END
```

----------

*(Compiled by DL)*

CategoryFiles  CategoryOutputFiles
