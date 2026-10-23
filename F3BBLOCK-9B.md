# F3BBLOCK-9B (Fix Correlation)
```

cd /SPC_Test/F3B-Number/
script
date
pwd
ls -l

cd test/
ls -l

ls -l /usr/local/bin/find_nofitP
find_nofitP > log/10cm/fitP-10cm-2.log
cat log/10cm/fitP-10cm-2.log

sh support/iterateEval.sh
cp evalOut.txt log/10cm/logResults-2.txt
cp evalImg.txt log/10cm/lowImg-2.txt
cp evalRedo.txt log/10cm/redo-2.txt


mkdir log/10cm/PINNOOT-2/

cp *.INN *.OOT log/10cm/PINNOOT-2/

sh rem_script.b
rm TESTFILES/*
rm TESTFILES1/*

date
exit

mv typescript typeLog/typescriptCor10b

```
