| Main ORex Page | https://orsci.lpl.arizona.edu | Starting place for much | Non-VPN, no password |
| --- | --- | --- | --- |
| ORex Wiki | https://orsci.lpl.arizona.edu/wiki/index.php/Main_Page | General technical info | Non-VPN, LDAP |
| ORex Computer Info | https://orsci.lpl.arizona.edu/wiki/index.php/Computers:Intro | Some details of which systems do what | Non-VPN, LDAP |
| Test Data Repository | https://spoc.lpl.arizona.edu/devel/spoc_apache/TestData/Viewer/ | Holds lots of test data.  Controlled by the SPOC | Non-VPN, AD |
| JIRA | http://conman.lpl.arizona.edu:8080 | software bug tracking | LDAP (Changed from VPN, Unique Password) |
| ODocs | https://soedms.as.arizona.edu/Login.aspx?t=1777d72d278b4471aaac1e210453363d | Official documents | Non-VPN, Unique Password |
| SPC Source Data | ormacsrv1.lpl.arizona.edu   /Volumes/Share/Shared/SPC-share/sourceData | Sets of shape models and flight DRM kernels | Non-VPN, Machine Password |
| Science Wiki | https://sciwik.lpl.arizona.edu/auth?send_token=no&redirect=https://sciwik.lpl.arizona.edu/wiki/projects/scienceteamwiki/Science_Team_Wiki.html | Wiki for the science teams to post and track info | Non-VPN, Unique Password |
| Old - Kernel Repository | https://spoc.lpl.arizona.edu/devel/spice/ | Contains primary and current SPICE kernels | Non-VPN, ??? Password |
| Science team DB | http://astraea:8080/# | Web access to SPOC DB | VPN, AD |


## SPOC Password Pain
| I need to access: | I need this type of password |
| --- | --- |
| @lpl.arizona.edu email | LPL |
| @orex.lpl.arizona.edu email | AD |
| https://orsci | LDAP |
| https://sciwik | sciwik |
| JIRA | JIRA |
| Network share | AD |
| ODOCS | odocs |
| OS X login | Local or AD |
| SVN | LDAP |
| UNIX/Linux Shell | LDAP |
| VPN | AD |
| Windows PC login | AD |
 

## Password Maintenance
- To reset your LDAP, log into
orshell.lpl.arizona.edu and run the passwd command there to reset.
- (From Tony)  You can reset by going to https://asteroidmail.orex.lpl.arizona.edu/owa and logging in (as orex\epalmer).  There is a change password option under the gear icon in the upper right.
- (From Tony at a later time)  Try going to https://passmanl.orex.lpl.arizona.edu and use the reset via email near top
- Info on the VPN:  http://orsci.lpl.arizona.edu/systems/docs/tutorials/adv_vpnsetup/vpn_adv_topic.html

```
I haven't taken the snapshots, which is why it's not written yet.
Here's the summary for Mac:

Open System Preferences -> Network
Click on "+"
Add:  Interface:  VPN
     VPN Type:   Cisco IPSec
     Service Name:  OREx
Click on "Create"

Server address:  orvpnout.lpl.arizona.edu
Account Name:    epalmer
Password:        Leave blank to prompt when connecting or enter

Click on "Authentication Settings"

Shared Secret:  tisergomp9/quoanVac=
Group Name:     LPL-VPN
```

## Specific Machines
| ormacsrv1 | Custom |
| --- | --- |
| ormacsrv2 | AD |
| ormacsrv3 | AD |
| ceres | LDAP |
| pallas | LDAP |


## AltWG data (at APL)
| AltWG Data | http://osiris-rex.jhuapl.edu/altwg/outputdata/bennu_nft_products/nftFromSPC/ | Products for NFT | Non-VPN, No pass |
| --- | --- | --- | --- |
| AltWG Data | http://osiris-rex.jhuapl.edu/altwg/outputdata/ | General products for the mission | Non-VPN, No pass |
| AltWG Software | http://osiris-rex.jhuapl.edu/altwg/ | Software tools created by the AltWG at APL | Non-VPN, password needed for full access |


## Other
| NAIF | http://naif.jpl.nasa.gov/naif/ | SPICE Toolkit and tools | Non-VPN, No password |
| --- | --- | --- | --- |
| NAIF Data | http://naif.jpl.nasa.gov/naif/data_comet.html | Front-end html for the ftp server | Non-VPN, No password |
