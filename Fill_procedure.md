Describe Fill_procedure here.

## Bob's procedures for fill with bigmap
```
..........................................
FILL WITH BIGMAP AND ITERATE
..........................................


/usr/local/bin/bigmap
.. INPUTS ..
XXXXXX
1
.005
.025
1
1
1
1
1
0
0
/usr/local/bin/SHOWMAP
XXXXXX
gc XXXXXX.pgm


cp INSIDE.TXT LIST.TXT
ed make_script.in     
cp /usr/local/spc/sds/PfillXXXXXX.seed make_scriptP.seed
ed make_scriptP.seed



./rem_script.b
rm -f ./TESTFILES/*
rm -f ./TESTFILES1/*
[ /usr/local/bin/MAKE_LMRKLISTX ]                                   <- if necessary
/usr/local/bin/make_scriptP


/usr/local/bin/find_nofitP


cp USED_MAPS.TXT LIST.TXT
/usr/local/bin/duplicates 
ed make_script.in

  cp /usr/local/spc/sds/Piterate1.seed make_scriptP.seed       <- most used
  cp /usr/local/spc/sds/Piterate1St.seed make_scriptP.seed
  cp /usr/local/spc/sds/Piterate1Sh.seed make_scriptP.seed
  cp /usr/local/spc/sds/Piterate1ShSt.seed make_scriptP.seed
  cp /usr/local/spc/sds/Piterate2.seed make_scriptP.seed       <- for ripples
  cp /usr/local/spc/sds/Piterate2St.seed make_scriptP.seed
  cp /usr/local/spc/sds/Piterate2Sh.seed make_scriptP.seed
  cp /usr/local/spc/sds/Piterate2ShSt.seed make_scriptP.seed

ed make_scriptP.seed


./rem_script.b
rm -f ./TESTFILES/*
rm -f ./TESTFILES1/*
[ /usr/local/bin/MAKE_LMRKLISTX ]                                   <- if necessary
/usr/local/bin/make_scriptP


/usr/local/bin/find_nofitP

```

## Bob's procedures for filling with shape
```
..........................................
FILL WITH SHAPE AND ITERATE
..........................................


cp LMRKLIST.TXT LIST.TXT
/usr/local/bin/duplicates 
ed make_script.in     
cp /usr/local/spc/sds/PfillSHAPE.seed make_scriptP.seed
ed make_scriptP.seed


./rem_script.b
rm -f ./TESTFILES/*
rm -f ./TESTFILES1/*
/usr/local/bin/MAKE_LMRKLISTX
/usr/local/bin/make_scriptP

..

/usr/local/bin/find_nofitP

..

cp /usr/local/spc/sds/Piterate2.seed make_scriptP.seed
ed make_scriptP.seed

cp cp /usr/local/spc/sds/Piterate1.seed make_scriptP.seed
ed make_scriptP.seed


./rem_script.b
rm -f ./TESTFILES/*
rm -f ./TESTFILES1/*
/usr/local/bin/MAKE_LMRKLISTX
/usr/local/bin/make_scriptP

..

/usr/local/bin/find_nofitP

```
