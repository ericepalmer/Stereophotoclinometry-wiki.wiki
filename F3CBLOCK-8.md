# F3CBLOCK-8 (Geometry)
```

cd /SPC_Test/F3C-Quality/
script
date
pwd
ls -l

cd test/
ls -l

ls -l /usr/local/bin/residuals
residuals
5 0.005 0.0002

grep ">>" RESIDUALS.TXT


awk '/\*/{print $1, $8, $9}' PICINFO.TXT | grep -v " 0"


rsync --exclude=IMAGEFILES -hapvP . ../back/

ls -l /usr/local/bin/geometry
geometry
120
30
y
n

residuals
5 0.005 0.0002

grep ">>" RESIDUALS.TXT
grep ">" MAPINFO.TXT


date
exit

mv typescript typeLog/typescriptGeo10

```
