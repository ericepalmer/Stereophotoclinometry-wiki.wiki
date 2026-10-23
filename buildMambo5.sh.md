# buildMambo5.sh
```


rm mamboOutput/LAT.txt
rm mamboOutput/LON.txt
rm mamboOutput/NUMBERPIC.txt
rm mamboOutput/PICTIMES.txt
rm mamboOutput/RESOLUTION.txt
rm mamboOutput/SCOBJ1.txt
rm mamboOutput/SCOBJ2.txt
rm mamboOutput/SCOBJ3.txt
rm mamboOutput/SZ1.txt
rm mamboOutput/SZ2.txt
rm mamboOutput/SZ3.txt
rm mamboOutput/VLM1.txt
rm mamboOutput/VLM2.txt
rm mamboOutput/VLM3.txt

list=`cat mamboOutput/lmrkname.txt`

for i in $list
do
grep $i MAPINFO.TXT | awk '{print $4}' >> mamboOutput/LAT.txt
grep $i MAPINFO.TXT | awk '{print $5}' >> mamboOutput/LON.txt
grep $i MAPINFO.TXT | awk '{print $7}' >> mamboOutput/NUMBERPIC.txt
grep VLM LMKFILES/$i.LMK | awk '{print $1}' >> mamboOutput/VLM1.txt
grep VLM LMKFILES/$i.LMK | awk '{print $2}' >> mamboOutput/VLM2.txt
grep VLM LMKFILES/$i.LMK | awk '{print $3}' >> mamboOutput/VLM3.txt
FUN=`awk '/PICTURES/{flag=1;next}/MAP/{flag=0}flag' LMKFILES/$i.LMK | cut -c -1$
for j in $FUN
do
grep $j PICINFO.TXT | cut -c 17-40 >> mamboOutput/PICTIMES.txt
grep $j PICINFO.TXT | awk '{print $6}' >> mamboOutput/RESOLUTION.txt
grep SCOBJ SUMFILES/$j.SUM | awk '{print $1}' >> mamboOutput/SCOBJ1.txt
grep SCOBJ SUMFILES/$j.SUM | awk '{print $2}' >> mamboOutput/SCOBJ2.txt
grep SCOBJ SUMFILES/$j.SUM | awk '{print $3}' >> mamboOutput/SCOBJ3.txt
grep SZ SUMFILES/$j.SUM | awk '{print $1}' >> mamboOutput/SZ1.txt
grep SZ SUMFILES/$j.SUM | awk '{print $2}' >> mamboOutput/SZ2.txt
grep SZ SUMFILES/$j.SUM | awk '{print $3}' >> mamboOutput/SZ3.txt
done
done

```
