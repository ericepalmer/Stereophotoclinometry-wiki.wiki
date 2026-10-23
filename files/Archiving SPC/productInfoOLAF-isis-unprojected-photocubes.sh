<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.01//EN" "http://www.w3.org/TR/html4/strict.dtd">
<html>
<head>
<meta http-equiv="X-UA-Compatible" content="IE=Edge">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Type" content="text/html;charset=utf-8">
<meta name="robots" content="noindex,nofollow">

<title>attachment:productInfoOLAF-isis-unprojected-photocubes.sh of Archiving SPC - SPC Wiki</title>
<script type="text/javascript" src="/wiki/common/js/common.js"></script>

<script type="text/javascript">
<!--
var search_hint = "Search";
//-->
</script>


<link rel="stylesheet" type="text/css" charset="utf-8" media="all" href="/wiki/classic/css/common.css">
<link rel="stylesheet" type="text/css" charset="utf-8" media="screen" href="/wiki/classic/css/screen.css">
<link rel="stylesheet" type="text/css" charset="utf-8" media="print" href="/wiki/classic/css/print.css">
<link rel="stylesheet" type="text/css" charset="utf-8" media="projection" href="/wiki/classic/css/projection.css">

<!-- css only for MS IE6/IE7 browsers -->
<!--[if lt IE 8]>
   <link rel="stylesheet" type="text/css" charset="utf-8" media="all" href="/wiki/classic/css/msie.css">
<![endif]-->


<link rel="alternate" title="SPC Wiki: Archiving SPC" href="/spc_wiki/Archiving%20SPC?diffs=1&amp;show_att=1&amp;action=rss_rc&amp;unique=0&amp;page=Archiving+SPC&amp;ddiffs=1" type="application/rss+xml">


<link rel="Start" href="/spc_wiki/HomePage">
<link rel="Alternate" title="Wiki Markup" href="/spc_wiki/Archiving%20SPC?action=raw">
<link rel="Alternate" media="print" title="Print View" href="/spc_wiki/Archiving%20SPC?action=print">
<link rel="Appendix" title="HexFiend.png" href="/spc_wiki/Archiving%20SPC?action=AttachFile&amp;do=view&amp;target=HexFiend.png">
<link rel="Appendix" title="HexFiend2.png" href="/spc_wiki/Archiving%20SPC?action=AttachFile&amp;do=view&amp;target=HexFiend2.png">
<link rel="Appendix" title="PDS4_replaceStrings.py" href="/spc_wiki/Archiving%20SPC?action=AttachFile&amp;do=view&amp;target=PDS4_replaceStrings.py">
<link rel="Appendix" title="productInfoOLAF-isis-global.sh" href="/spc_wiki/Archiving%20SPC?action=AttachFile&amp;do=view&amp;target=productInfoOLAF-isis-global.sh">
<link rel="Appendix" title="productInfoOLAF-isis-unprojected-photocubes.sh" href="/spc_wiki/Archiving%20SPC?action=AttachFile&amp;do=view&amp;target=productInfoOLAF-isis-unprojected-photocubes.sh">
<link rel="Appendix" title="productInfoOLAF-isis-unprojected-topocubes.sh" href="/spc_wiki/Archiving%20SPC?action=AttachFile&amp;do=view&amp;target=productInfoOLAF-isis-unprojected-topocubes.sh">
<link rel="Search" href="/spc_wiki/FindPage">
<link rel="Index" href="/spc_wiki/TitleIndex">
<link rel="Glossary" href="/spc_wiki/WordIndex">
<link rel="Help" href="/spc_wiki/HelpOnFormatting">
</head>

<body  lang="en" dir="ltr">



<div id="header">
<div id="logo"><a href="/spc_wiki/HomePage"><img src="/wiki/common/moinmoin.png" alt="MoinMoin Logo"></a></div>

<form id="searchform" method="get" action="/spc_wiki/Archiving%20SPC">
<div>
<input type="hidden" name="action" value="fullsearch">
<input type="hidden" name="context" value="180">
<label for="searchinput">Search:</label>
<input id="searchinput" type="text" name="value" value="" size="20"
    onfocus="searchFocus(this)" onblur="searchBlur(this)"
    onkeyup="searchChange(this)" onchange="searchChange(this)" alt="Search">
<input id="titlesearch" name="titlesearch" type="submit"
    value="Titles" alt="Search Titles">
<input id="fullsearch" name="fullsearch" type="submit"
    value="Text" alt="Search Full Text">
</div>
</form>
<script type="text/javascript">
<!--// Initialize search form
var f = document.getElementById('searchform');
f.getElementsByTagName('label')[0].style.display = 'none';
var e = document.getElementById('searchinput');
searchChange(e);
searchBlur(e);
//-->
</script>

<ul id="username"><li><a href="/spc_wiki/Archiving%20SPC?action=login" id="login" rel="nofollow">Login</a></li></ul>
<div id="locationline">


<ul id="pagelocation">
<li>attachment:productInfoOLAF-isis-unprojected-photocubes.sh of Archiving SPC</li>
</ul>

</div>

<ul id="iconbar">
<li><a href="/spc_wiki/Archiving%20SPC?action=edit" rel="nofollow" title="Edit"><img alt="Edit" height="12" src="/wiki/classic/img/moin-edit.png" title="Edit" width="12" /></a></li>
<li><a href="/spc_wiki/Archiving%20SPC" rel="nofollow" title="View"><img alt="View" height="13" src="/wiki/classic/img/moin-show.png" title="View" width="12" /></a></li>
<li><a href="/spc_wiki/Archiving%20SPC?action=diff" rel="nofollow" title="Diffs"><img alt="Diffs" height="11" src="/wiki/classic/img/moin-diff.png" title="Diffs" width="15" /></a></li>
<li><a href="/spc_wiki/Archiving%20SPC?action=info" rel="nofollow" title="Info"><img alt="Info" height="11" src="/wiki/classic/img/moin-info.png" title="Info" width="12" /></a></li>
<li><a href="/spc_wiki/Archiving%20SPC?action=subscribe" rel="nofollow" title="Subscribe"><img alt="Subscribe" height="10" src="/wiki/classic/img/moin-subscribe.png" title="Subscribe" width="14" /></a></li>
<li><a href="/spc_wiki/Archiving%20SPC?action=raw" rel="nofollow" title="Raw"><img alt="Raw" height="13" src="/wiki/classic/img/moin-raw.png" title="Raw" width="12" /></a></li>
<li><a href="/spc_wiki/Archiving%20SPC?action=print" rel="nofollow" title="Print"><img alt="Print" height="14" src="/wiki/classic/img/moin-print.png" title="Print" width="16" /></a></li>
</ul>


<ul id="navibar">
<li class="wikilink"><a href="/spc_wiki/RecentChanges">RecentChanges</a></li><li class="wikilink"><a href="/spc_wiki/FindPage">FindPage</a></li><li class="wikilink"><a href="/spc_wiki/SiteNavigation">SiteNavigation</a></li><li class="wikilink"><a href="/spc_wiki/HelpContents">HelpContents</a></li><li class="current"><a href="/spc_wiki/Archiving%20SPC">Archiving SPC</a></li>
</ul>


</div>



<div id="page" lang="en" dir="ltr">

<div dir="ltr" id="content" lang="en"><span class="anchor" id="top"></span>
<h2>Attachment 'productInfoOLAF-isis-unprojected-photocubes.sh'</h2><a class="download" href="/spc_wiki/Archiving%20SPC?action=AttachFile&amp;do=get&amp;target=productInfoOLAF-isis-unprojected-photocubes.sh">Download</a><br><br>Current configuration does not allow embedding of the file productInfoOLAF-isis-unprojected-photocubes.sh because of its mimetype application/x-sh.: <a href="/spc_wiki/Archiving%20SPC?action=AttachFile&amp;do=get&amp;target=productInfoOLAF-isis-unprojected-photocubes.sh">productInfoOLAF-isis-unprojected-photocubes.sh</a><h2>Attached Files</h2>To refer to attachments on a page, use <strong><tt>attachment:filename</tt></strong>,  as shown below in the list of files.  Do <strong>NOT</strong> use the URL of the <tt>[get]</tt> link,  since this is subject to change and can break easily.<script>
function checkAll(bx, targets_name) {
  var cbs = document.getElementsByTagName('input');
  for(var i=0; i < cbs.length; i++) {
    if(cbs[i].type == 'checkbox' && cbs[i].name == targets_name) {
      cbs[i].checked = bx.checked;
    }
  }
}
</script>
<form method="POST">
<input type="hidden" name="action" value="AttachFile">
<input type="hidden" name="do" value="multifile">
<ul><li>[<a href="/spc_wiki/Archiving%20SPC?action=AttachFile&amp;do=get&amp;target=HexFiend.png">get</a>&nbsp;| <a href="/spc_wiki/Archiving%20SPC?action=AttachFile&amp;do=view&amp;target=HexFiend.png">view</a>]<input type="checkbox" name="fn" value="HexFiend.png"> (2022-02-21 09:42:32, 629.9 KB) [[attachment:HexFiend.png]]</li><li>[<a href="/spc_wiki/Archiving%20SPC?action=AttachFile&amp;do=get&amp;target=HexFiend2.png">get</a>&nbsp;| <a href="/spc_wiki/Archiving%20SPC?action=AttachFile&amp;do=view&amp;target=HexFiend2.png">view</a>]<input type="checkbox" name="fn" value="HexFiend2.png"> (2022-02-21 09:52:54, 629.9 KB) [[attachment:HexFiend2.png]]</li><li>[<a href="/spc_wiki/Archiving%20SPC?action=AttachFile&amp;do=get&amp;target=PDS4_replaceStrings.py">get</a>&nbsp;| <a href="/spc_wiki/Archiving%20SPC?action=AttachFile&amp;do=view&amp;target=PDS4_replaceStrings.py">view</a>]<input type="checkbox" name="fn" value="PDS4_replaceStrings.py"> (2022-07-07 10:53:06, 3.1 KB) [[attachment:PDS4_replaceStrings.py]]</li><li>[<a href="/spc_wiki/Archiving%20SPC?action=AttachFile&amp;do=get&amp;target=productInfoOLAF-isis-global.sh">get</a>&nbsp;| <a href="/spc_wiki/Archiving%20SPC?action=AttachFile&amp;do=view&amp;target=productInfoOLAF-isis-global.sh">view</a>]<input type="checkbox" name="fn" value="productInfoOLAF-isis-global.sh"> (2022-11-18 13:39:27, 4.9 KB) [[attachment:productInfoOLAF-isis-global.sh]]</li><li>[<a href="/spc_wiki/Archiving%20SPC?action=AttachFile&amp;do=get&amp;target=productInfoOLAF-isis-unprojected-photocubes.sh">get</a>&nbsp;| <a href="/spc_wiki/Archiving%20SPC?action=AttachFile&amp;do=view&amp;target=productInfoOLAF-isis-unprojected-photocubes.sh">view</a>]<input type="checkbox" name="fn" value="productInfoOLAF-isis-unprojected-photocubes.sh"> (2023-04-26 10:51:18, 6.3 KB) [[attachment:productInfoOLAF-isis-unprojected-photocubes.sh]]</li><li>[<a href="/spc_wiki/Archiving%20SPC?action=AttachFile&amp;do=get&amp;target=productInfoOLAF-isis-unprojected-topocubes.sh">get</a>&nbsp;| <a href="/spc_wiki/Archiving%20SPC?action=AttachFile&amp;do=view&amp;target=productInfoOLAF-isis-unprojected-topocubes.sh">view</a>]<input type="checkbox" name="fn" value="productInfoOLAF-isis-unprojected-topocubes.sh"> (2023-04-26 10:56:08, 5.5 KB) [[attachment:productInfoOLAF-isis-unprojected-topocubes.sh]]</li></ul><input type="checkbox" onclick="checkAll(this, 'fn')">&nbsp;All files&nbsp;|&nbsp;Selected Files:
<input type="radio" name="multifile" value="rm">delete</input>
<input type="radio" name="multifile" value="mv">move to page</input>
<input type="radio" name="multifile" value="cp">copy to page</input>
<input type="text" name="multi_dest_pagename" value="Archiving SPC">
<input type="submit" value="Do it.">
</form><p>You are not allowed to attach a file to this page.</p><span class="anchor" id="bottom"></span></div>
<div id="pagebottom"></div>
</div>


<div id="footer"><ul class="editbar"><li><span class="disabled">Immutable Page</span></li></ul><p><a href="/spc_wiki/Archiving%20SPC?action=refresh" rel="nofollow">DeleteCache</a> (cached 2026-10-03 05:26:02)</p><p>Or try one of these actions: <a href="/spc_wiki/Archiving%20SPC?action=AttachFile" rel="nofollow">AttachFile</a>, <a href="/spc_wiki/Archiving%20SPC?action=CreatePdfDocument" rel="nofollow">CreatePdfDocument</a>, <a href="/spc_wiki/Archiving%20SPC?action=Despam" rel="nofollow">Despam</a>, <a href="/spc_wiki/Archiving%20SPC?action=LikePages" rel="nofollow">LikePages</a>, <a href="/spc_wiki/Archiving%20SPC?action=Load" rel="nofollow">Load</a>, <a href="/spc_wiki/Archiving%20SPC?action=LocalSiteMap" rel="nofollow">LocalSiteMap</a>, <a href="/spc_wiki/Archiving%20SPC?action=PackagePages" rel="nofollow">PackagePages</a>, <a href="/spc_wiki/Archiving%20SPC?action=RenderAsDocbook" rel="nofollow">RenderAsDocbook</a>, <a href="/spc_wiki/Archiving%20SPC?action=RenderAsOpenDocument" rel="nofollow">RenderAsOpenDocument</a>, <a href="/spc_wiki/Archiving%20SPC?action=Save" rel="nofollow">Save</a>, <a href="/spc_wiki/Archiving%20SPC?action=SlideShow" rel="nofollow">SlideShow</a>, <a href="/spc_wiki/Archiving%20SPC?action=SpellCheck" rel="nofollow">SpellCheck</a>, <a href="/spc_wiki/Archiving%20SPC?action=SubscribeUser" rel="nofollow">SubscribeUser</a>, <a href="/spc_wiki/Archiving%20SPC?action=SyncPages" rel="nofollow">SyncPages</a></p>
</div>
<ul id="credits">
<li><a href="http://moinmo.in/" title="This site uses the MoinMoin Wiki software.">MoinMoin Powered</a></li><li><a href="http://moinmo.in/Python" title="MoinMoin is written in Python.">Python Powered</a></li><li><a href="http://moinmo.in/GPL" title="MoinMoin is GPL licensed.">GPL licensed</a></li><li><a href="http://validator.w3.org/check?uri=referer" title="Click here to validate this page.">Valid HTML 4.01</a></li>
</ul>


</body>
</html>

