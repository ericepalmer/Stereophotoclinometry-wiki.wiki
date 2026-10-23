# Block 6B - Bigmap Tiling
#### This is version 0 - as of 23 Feb 2016
## Description
This block tiles a bigmap with a new suite of landmarks. Bigmap and maplet parameters
are specified by the user, using the bigmap in files contained in 
/SPC_Test/F3-base/base/support/ and the [lithos](lithos) options contained in the seed files in /SPC_Test/F3-base/base/scripts/.

## Assumptions
- You have invoked a Bourne-Again Shell (bash) on ormacsrv1.lpl.arizona.edu

- You have completed the processing steps in Block 1 - Setup Directory V0
- You have set up the test sub-directory following the steps in Block 0
- You have ingested and registered test images following the steps in:
 - Block 2
 - Block 3

## User inputs
- **bigmapName** - Name of bigmap .in file located in /SPC_Test/Working/lsupport/ (for example, 'TILE20.in')
- **GSD** - Maplet Ground Sample Distance in km (for example, '0.0002')

## Procedure
### 1. Initial Inputs
```
GSD=0.00020
bigmapName=TILE20
```

### 2. Set-up
```
cd /SPC_Test/$testID/test/
script
date
pwd
ls -l
ls -l /usr/local/bin
rm LMRKLIST1.TXT           # Empties the list of new landmarks

```

### 3. Make tiling bigmap
```
echo "Bigmap .in file: support/$bigmapName.in"
cat lsupport/$bigmapName.in
ls -l /usr/local/bin/bigmap
bigmap < lsupport/$bigmapName.in 
```

### 4. Check resulting file
```

echo $bigmapName | showmap
convert $bigmapName.pgm ~/send/$bigmapName.jpg
```

### 5. Setup tiling
```
/bin/cp -f MAPFILES/$bigmapName.MAP MAPFILES/XXXXXX.MAP

ls -l /usr/local/bin/map_coverage
echo "XXXXXX" > map_coverage.in
echo 0 >> map_coverage.in
echo $GSD >> map_coverage.in
map_coverage < map_coverage.in
convert coverage_m.pgm ~/send/$bigmapName-beforeTiling.jpg

echo "N" | make_tilefile | tee make_tilefile.out
sed 1d make_tilefile.out > temp.out
echo "XXXXXX" > make_scriptT.in
echo "scripts/$GSD.seed" >> make_scriptT.in
cat temp.out >> make_scriptT.in 
cat make_scriptT.in
make_scriptT
ls -l
```

### 6. Invoke tiling script
```
cat INIT_LITHOS.TXT
lithos -v
nohup sh run_script.b &
```


### 7. Monitor progress
```
ls -l *.INN *.OOT
find_nofitT
sh support/logEvalP.sh
```


### 8. Clean directory
```
sh rem_script.b
rm TESTFILES/*
rm TESTFILES1/*
```

### 9. Complete procedure
```
exit
mv typescript typescript-$bigmapName
```

----------

*(Compiled by DL)*
