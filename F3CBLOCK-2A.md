# F3CBLOCK-2A (Tile 20cm)
### Adapted from DL
```

cd /SPC_Test/F3C-Quality/
script
date
pwd
ls -l

cd test/
ls -l

ls -l scripts/
ls -l support/

cat support/TILE20.in

ls -l /usr/local/bin/bigmap
bigmap < support/TILE20.in
cp MAPFILES/TILE20.MAP MAPFILES/XXXXXX.MAP

ls -l /usr/local/bin/map_coverage
map_coverage
TILE20
0 0.0002

ls -l /usr/local/bin/make_tilfile
echo "N" | make_tilefile > out
sed -i '' '1d' out

echo "XXXXXX" > make_scriptT.in
echo "scripts/XXX020.seed" >> make_scriptT.in
cat out >> make_scriptT.in
cat make_scriptT.in

rm -f LMRKLIST1.TXT

ls -l /usr/local/bin/make_scriptT
make_scriptT
ls -l

cat INIT_LITHOS.TXT
lithos -v

nohup sh run_script.b &

mkdir log/20cm/

cp run_script.b log/20cm/

date
exit

mv typescript typeLog/typescriptTile20

```
