# F3BBLOCK-19B (Fix Correlation)
```

cd /SPC_Test/F3B-Number/
script
date
pwd
ls -l

cd test/
ls -l

ls -l /usr/local/bin/find_nofitP
find_nofitP > log/5cm/fitP-5cm-3.log
cat log/5cm/fitP-5cm-3.log

sh support/iterateEval.sh
cp evalOut.txt log/5cm/logResults-3.txt
cp evalImg.txt log/5cm/lowImg-3.txt
cp evalRedo.txt log/5cm/redo-3.txt


mkdir log/5cm/PINNOOT-3/

cp *.INN *.OOT log/5cm/PINNOOT-3/

sh rem_script.b
rm TESTFILES/*
rm TESTFILES1/*

date
exit

mv typescript typeLog/typescriptCor5c

```
