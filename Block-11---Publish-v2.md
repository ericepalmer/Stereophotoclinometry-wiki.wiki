# Block 11 - Publish V2
-----
## Description
What to do when a model is "ready"

-----
## Publish Limber
```
  mkdir toFDS-limber-300A
  /bin/cp SHAPEFILES/limber-300A-512 toFDS-limber-300A
  /bin/cp make_sumfiles.in toFDS-limber-300A
  /bin/cp make_sumfiles.txt toFDS-limber-300A
  out=`grep tpc INIT_LITHOS.TXT | cut -c 6-`
  echo $out
  /bin/cp $out toFDS-limber-300A
  rsync -hapv toFDS-limber-300A ormacsrv1.lpl.arizona.edu:/archive/spc_distro
```

### Notify
Email fds and altwg

mailto: orex-nav-ops@orex.lpl.arizona.edu

-----
## Publish SPC
### Set-up
### Tidy
### Publish
### Scrub Files
### Check Work
### Notify
