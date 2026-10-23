# F3CBLOCK-12 (Fix number of images)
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

awk '/0.0500 m/{print $1, $7}' MAPINFO.TXT > imnumber.txt
cat imnumber.txt


awk '/F3C/{print $1, $8}' PICINFO.TXT > lmnumber.txt
cat lmnumber.txt


mv imnumber.txt lmnumber.txt log/5cm/

date
exit

mv typescript typeLog/typescriptImg5a

```
