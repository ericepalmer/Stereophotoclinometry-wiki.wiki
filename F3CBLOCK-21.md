# F3CBLOCK-21 (Evaluation)
```

cd /SPC_Test/F3C-Quality/
script
date
pwd
ls -l

cd test/
ls -l

ls -l /usr/local/bin/bigmap
cat support/EVAL20.in
bigmap < support/EVAL20.in
cp MAPFILES/EVAL20.MAP log/5cm/

Maplet2FITS MAPFILES/EVAL20.MAP fit
FITS2OBJ --local fit EVAL20.obj
rm fit

CompareOBJ

CompareOBJ EVAL20.obj truth/truthTAG1-5cm-1.1K.obj > log/5cm/CompOBJout.txt
cat log/5cm/CompOBJout.txt

CompareOBJ --compute-optimal-translation-and-rotation EVAL20.obj truth/truthTAG1-5cm-1.1K> log/5cm/CompOBJout-RT.txt
cat log/5cm/CompOBJout-RT.txt

date
exit

mv typescript typeLog/typescriptEval5

```
