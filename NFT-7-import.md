Do this for every tar file that is created for the nftLandmarks in nftConfig


Clear everything 
```
murphy
rm -r NEW_FILES NEWLIST.TXT
sh rem_script.b
rm -f ./TESTFILES/*
rm -f ./TESTFILES1/*
```

Remember to set the variables
* ID=00000
* Res=0


Get files ready (only let Kristina do this)
```

logP=log/$ID$Res
mkdir -p $logP


echo nft=$ID > config/nftID
echo res=$Res >> config/nftID

checkVar $ID $Res $logP

echo "Importing $ID $Res" | tee -a notes
tar -xvf nftConfig/nftLandmarks-${ID}$Res.tar
```


```
IMPORT
/bin/mv -f NEWLIST.TXT make_script.in

relink.sh support/importScript.seed make_scriptF.seed

make_scriptF
```

Run me
```
nohup sh run_script.b 

```

Check and finish
```
grep A00001 LMRKLIST.TXT
find_nofit | tee fit
grep Comments *.OOT | cut -c 12-17 > nftConfig/postImport-${ID}$Res.txt

nftBlockFinish.sh nft.$ID


sh rem_script.b
rm TESTFILES*/*

```
