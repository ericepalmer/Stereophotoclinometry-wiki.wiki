From Gaskell's AAA.TXT, posted in ~/Dropbox/Dawn-shape/Vesta in Nov 2011.

```

..................................
IMPORT
..................................

rm -f LMRKLIST1.TXT

Copy NEW_FILES to central directory

~/Planets/Real/Utilities/IMPORTL.e

cp NEWLIST.TXT make_script.in

ed make_script.in

run regular batch with seed:

n
n
g
u
1
o
RECENT
n
1
q
END

./rem_script.b
rm -f ./TESTFILES/*
rm -f ./TESTFILES1/*
~/Planets/Real/Utilities/make_scriptF.e
./run_script.b &
~/Planets/Real/Utilities/find_nofit.e
ls -ltr *.OOT

rm -f LMRKLIST1.TXT

```
