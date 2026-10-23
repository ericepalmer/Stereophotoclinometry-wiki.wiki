<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.01//EN" "http://www.w3.org/TR/html4/strict.dtd">
<html>
<head>
<meta http-equiv="X-UA-Compatible" content="IE=Edge">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Type" content="text/html;charset=utf-8">
<meta name="robots" content="noindex,nofollow">

<title>attachment:PDS4_replaceStrings.py of Archiving SPC - SPC Wiki</title>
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
<li>attachment:PDS4_replaceStrings.py of Archiving SPC</li>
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
<h2>Attachment 'PDS4_replaceStrings.py'</h2><a class="download" href="/spc_wiki/Archiving%20SPC?action=AttachFile&amp;do=get&amp;target=PDS4_replaceStrings.py">Download</a><br><br><span class="anchor" id="line-1"></span><div class="highlight text"><div class="codearea" dir="ltr" lang="en">
<script type="text/javascript">
function isnumbered(obj) {
  return obj.childNodes.length && obj.firstChild.childNodes.length && obj.firstChild.firstChild.className == 'LineNumber';
}
function nformat(num,chrs,add) {
  var nlen = Math.max(0,chrs-(''+num).length), res = '';
  while (nlen>0) { res += ' '; nlen-- }
  return res+num+add;
}
function addnumber(did, nstart, nstep) {
  var c = document.getElementById(did), l = c.firstChild, n = 1;
  if (!isnumbered(c)) {
    if (typeof nstart == 'undefined') nstart = 1;
    if (typeof nstep  == 'undefined') nstep = 1;
    var n = nstart;
    while (l != null) {
      if (l.tagName == 'SPAN') {
        var s = document.createElement('SPAN');
        var a = document.createElement('A');
        s.className = 'LineNumber';
        a.appendChild(document.createTextNode(nformat(n,4,'')));
        a.href = '#' + did + '_' + n;
        s.appendChild(a);
        s.appendChild(document.createTextNode(' '));
        n += nstep;
        if (l.childNodes.length) {
          l.insertBefore(s, l.firstChild);
        }
        else {
          l.appendChild(s);
        }
      }
      l = l.nextSibling;
    }
  }
  return false;
}
function remnumber(did) {
  var c = document.getElementById(did), l = c.firstChild;
  if (isnumbered(c)) {
    while (l != null) {
      if (l.tagName == 'SPAN' && l.firstChild.className == 'LineNumber') l.removeChild(l.firstChild);
      l = l.nextSibling;
    }
  }
  return false;
}
function togglenumber(did, nstart, nstep) {
  var c = document.getElementById(did);
  if (isnumbered(c)) {
    remnumber(did);
  } else {
    addnumber(did,nstart,nstep);
  }
  return false;
}
</script>

<script type="text/javascript">
document.write('<a href="#" onclick="return togglenumber(\'CA-03a18c83c40ec43c44cd7b33516d2e5094648c26\', 1, 1);" \
                class="codenumbers">Toggle line numbers<\/a>');
</script>
<pre dir="ltr" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26" lang="en"><span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_1">   1</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_1"></span><span class="anchor" id="line-1-1"></span><span class="Comment">#!/usr/bin/env python</span></span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_2">   2</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_2"></span><span class="anchor" id="line-2"></span><span class="ResWord">import</span> <span class="ID">os</span>, <span class="ID">fnmatch</span>, <span class="ID">shutil</span></span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_3">   3</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_3"></span><span class="anchor" id="line-3"></span></span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_4">   4</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_4"></span><span class="anchor" id="line-4"></span><span class="Comment">#method to backup files before running findReplace()</span></span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_5">   5</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_5"></span><span class="anchor" id="line-5"></span><span class="ResWord">def</span> <span class="ID">findAndBackup</span>(<span class="ID">directory</span>, <span class="ID">filePattern</span>):</span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_6">   6</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_6"></span><span class="anchor" id="line-6"></span>    <span class="ResWord">for</span> <span class="ID">path</span>, <span class="ID">dirs</span>, <span class="ID">files</span> <span class="ResWord">in</span> <span class="ID">os</span>.<span class="ID">walk</span>(<span class="ID">os</span>.<span class="ID">path</span>.<span class="ID">abspath</span>(<span class="ID">directory</span>)):</span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_7">   7</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_7"></span><span class="anchor" id="line-7"></span>        <span class="ResWord">for</span> <span class="ID">filename</span> <span class="ResWord">in</span> <span class="ID">fnmatch</span>.<span class="ID">filter</span>(<span class="ID">files</span>, <span class="ID">filePattern</span>):</span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_8">   8</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_8"></span><span class="anchor" id="line-8"></span>            <span class="ID">filepath</span> = <span class="ID">os</span>.<span class="ID">path</span>.<span class="ID">join</span>(<span class="ID">path</span>, <span class="ID">filename</span>)</span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_9">   9</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_9"></span><span class="anchor" id="line-9"></span>            <span class="ID">backup</span> = <span class="ID">filepath</span> + <span class="String">"</span><span class="String">.bak</span><span class="String">"</span></span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_10">  10</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_10"></span><span class="anchor" id="line-10"></span>            <span class="ID">shutil</span>.<span class="ID">copy</span> (<span class="ID">filepath</span>, <span class="ID">backup</span>)</span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_11">  11</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_11"></span><span class="anchor" id="line-11"></span>            <span class="ResWord">print</span> (<span class="ID">filepath</span> + <span class="String">"</span><span class="String"> =&gt; </span><span class="String">"</span> + <span class="ID">backup</span>)</span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_12">  12</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_12"></span><span class="anchor" id="line-12"></span></span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_13">  13</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_13"></span><span class="anchor" id="line-13"></span><span class="Comment">#send two arrays for string find and replace</span></span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_14">  14</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_14"></span><span class="anchor" id="line-14"></span><span class="ResWord">def</span> <span class="ID">findReplace</span>(<span class="ID">directory</span>, <span class="ID">find_array</span>, <span class="ID">replace_array</span>, <span class="ID">filePattern</span>):</span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_15">  15</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_15"></span><span class="anchor" id="line-15"></span>    <span class="ResWord">for</span> <span class="ID">path</span>, <span class="ID">dirs</span>, <span class="ID">files</span> <span class="ResWord">in</span> <span class="ID">os</span>.<span class="ID">walk</span>(<span class="ID">os</span>.<span class="ID">path</span>.<span class="ID">abspath</span>(<span class="ID">directory</span>)):</span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_16">  16</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_16"></span><span class="anchor" id="line-16"></span>        <span class="ResWord">for</span> <span class="ID">filename</span> <span class="ResWord">in</span> <span class="ID">fnmatch</span>.<span class="ID">filter</span>(<span class="ID">files</span>, <span class="ID">filePattern</span>):</span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_17">  17</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_17"></span><span class="anchor" id="line-17"></span>            <span class="ID">filepath</span> = <span class="ID">os</span>.<span class="ID">path</span>.<span class="ID">join</span>(<span class="ID">path</span>, <span class="ID">filename</span>)</span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_18">  18</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_18"></span><span class="anchor" id="line-18"></span>            <span class="ResWord">with</span> <span class="ResWord">open</span>(<span class="ID">filepath</span>) <span class="ResWord">as</span> <span class="ID">f</span>:</span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_19">  19</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_19"></span><span class="anchor" id="line-19"></span>                <span class="ID">s</span> = <span class="ID">f</span>.<span class="ID">read</span>()</span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_20">  20</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_20"></span><span class="anchor" id="line-20"></span>            <span class="ResWord">for</span> <span class="ID">i</span> <span class="ResWord">in</span> <span class="ResWord">range</span>(<span class="ResWord">len</span>(<span class="ID">find_array</span>)):</span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_21">  21</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_21"></span><span class="anchor" id="line-21"></span>                <span class="ID">s</span> = <span class="ID">s</span>.<span class="ID">replace</span>(<span class="ID">find_array</span>[<span class="ID">i</span>], <span class="ID">replace_array</span>[<span class="ID">i</span>])</span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_22">  22</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_22"></span><span class="anchor" id="line-22"></span>                <span class="Comment">#replace XFILENAMEX if found</span></span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_23">  23</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_23"></span><span class="anchor" id="line-23"></span>                <span class="ID">file_noExt</span> = <span class="ID">os</span>.<span class="ID">path</span>.<span class="ID">basename</span>(<span class="ID">filename</span>).<span class="ID">split</span>(<span class="String">'</span><span class="String">.</span><span class="String">'</span>)[<span class="Number">0</span>]</span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_24">  24</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_24"></span><span class="anchor" id="line-24"></span>                <span class="ID">file_noExt</span> = <span class="ID">file_noExt</span>.<span class="ID">lower</span>()</span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_25">  25</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_25"></span><span class="anchor" id="line-25"></span>                <span class="ID">s</span> = <span class="ID">s</span>.<span class="ID">replace</span>(<span class="String">"</span><span class="String">XFILENAMEX</span><span class="String">"</span>,<span class="ID">file_noExt</span>)</span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_26">  26</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_26"></span><span class="anchor" id="line-26"></span>            <span class="ResWord">with</span> <span class="ResWord">open</span>(<span class="ID">filepath</span>, <span class="String">"</span><span class="String">w</span><span class="String">"</span>) <span class="ResWord">as</span> <span class="ID">f</span>:</span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_27">  27</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_27"></span><span class="anchor" id="line-27"></span>                <span class="ID">f</span>.<span class="ID">write</span>(<span class="ID">s</span>)</span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_28">  28</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_28"></span><span class="anchor" id="line-28"></span></span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_29">  29</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_29"></span><span class="anchor" id="line-29"></span><span class="ResWord">def</span> <span class="ID">main</span>():</span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_30">  30</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_30"></span><span class="anchor" id="line-30"></span></span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_31">  31</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_31"></span><span class="anchor" id="line-31"></span>    <span class="Comment">#optional to run. Best to backup or zip whole directory though</span></span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_32">  32</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_32"></span><span class="anchor" id="line-32"></span>    <span class="Comment">#    findAndBackup(".","*.xml")</span></span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_33">  33</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_33"></span><span class="anchor" id="line-33"></span></span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_34">  34</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_34"></span><span class="anchor" id="line-34"></span>    <span class="Comment">#initialize empty arrays</span></span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_35">  35</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_35"></span><span class="anchor" id="line-35"></span>    <span class="ID">in_str</span>=[]</span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_36">  36</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_36"></span><span class="anchor" id="line-36"></span>    <span class="ID">re_str</span>=[]</span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_37">  37</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_37"></span><span class="anchor" id="line-37"></span></span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_38">  38</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_38"></span><span class="anchor" id="line-38"></span>    <span class="Comment">#update unique logical identifier</span></span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_39">  39</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_39"></span><span class="anchor" id="line-39"></span>    <span class="Comment">#urn:nasa:pds:body_mission_instrument_type_author_year:data:vevft201_lot</span></span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_40">  40</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_40"></span><span class="anchor" id="line-40"></span>    <span class="Comment">#Note the XFILENAMEX will get replaced above in recursive loop with the filename (no extension)</span></span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_41">  41</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_41"></span><span class="anchor" id="line-41"></span>    <span class="ID">in_str</span>.<span class="ID">append</span>(<span class="String">"""</span><span class="String">$</span><span class="String">{LOGICAL_IDENTIFIER}</span><span class="String">"""</span>)</span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_42">  42</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_42"></span><span class="anchor" id="line-42"></span>    <span class="ID">re_str</span>.<span class="ID">append</span>(<span class="String">"""</span><span class="String">urn:nasa:pds:lunar_lro_lroc_topography_domingue_2022:data:XFILENAMEX</span><span class="String">"""</span>)</span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_43">  43</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_43"></span><span class="anchor" id="line-43"></span></span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_44">  44</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_44"></span><span class="anchor" id="line-44"></span>    <span class="Comment">#update investigation area </span></span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_45">  45</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_45"></span><span class="anchor" id="line-45"></span>    <span class="ID">in_str</span>.<span class="ID">append</span>(<span class="String">"""</span><span class="String">$</span><span class="String">{INVESTIGATION_AREA_NAME}</span><span class="String">"""</span>)</span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_46">  46</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_46"></span><span class="anchor" id="line-46"></span>    <span class="ID">re_str</span>.<span class="ID">append</span>(<span class="String">"""</span><span class="String">Lunar Reconnaissance Orbiter</span><span class="String">"""</span>)</span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_47">  47</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_47"></span><span class="anchor" id="line-47"></span></span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_48">  48</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_48"></span><span class="anchor" id="line-48"></span>    <span class="Comment">#update investigation area lid reference</span></span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_49">  49</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_49"></span><span class="anchor" id="line-49"></span>    <span class="ID">in_str</span>.<span class="ID">append</span>(<span class="String">"""</span><span class="String">$</span><span class="String">{INVESTIGATION_AREA_LID_REFERENCE}</span><span class="String">"""</span>)</span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_50">  50</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_50"></span><span class="anchor" id="line-50"></span>    <span class="ID">re_str</span>.<span class="ID">append</span>(<span class="String">"""</span><span class="String">urn:nasa:pds:context:instrument_host:spacecraft.lro</span><span class="String">"""</span>)</span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_51">  51</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_51"></span><span class="anchor" id="line-51"></span></span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_52">  52</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_52"></span><span class="anchor" id="line-52"></span>    <span class="Comment">#update Observing_System_Component. Also currently GDAL defaults to "spacecraft" </span></span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_53">  53</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_53"></span><span class="anchor" id="line-53"></span>    <span class="Comment"># but I think "instrument" would be better here and matches the observing system name used.</span></span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_54">  54</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_54"></span><span class="anchor" id="line-54"></span>    <span class="ID">in_str</span>.<span class="ID">append</span>(<span class="String">"""</span><span class="String">$</span><span class="String">{OBSERVING_SYSTEM_NAME}</span><span class="String">"""</span>)</span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_55">  55</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_55"></span><span class="anchor" id="line-55"></span>    <span class="ID">re_str</span>.<span class="ID">append</span>(<span class="String">"""</span><span class="String">Lunar Reconnaissance Orbiter Camera</span><span class="String">"""</span>)</span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_56">  56</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_56"></span><span class="anchor" id="line-56"></span>    <span class="Comment"># part 2 of this replacement</span></span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_57">  57</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_57"></span><span class="anchor" id="line-57"></span>    <span class="ID">in_str</span>.<span class="ID">append</span>(<span class="String">"""</span><span class="String">&lt;type&gt;Spacecraft&lt;/type&gt;</span><span class="String">"""</span>)</span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_58">  58</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_58"></span><span class="anchor" id="line-58"></span>    <span class="ID">re_str</span>.<span class="ID">append</span>(<span class="String">"""</span><span class="String">&lt;type&gt;Instrument&lt;/type&gt;</span><span class="String">"""</span>)</span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_59">  59</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_59"></span><span class="anchor" id="line-59"></span></span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_60">  60</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_60"></span><span class="anchor" id="line-60"></span>    <span class="Comment">#update several sections, lower and upper case Moon_2000, ${TARGET_TYPE}, #${target_type}</span></span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_61">  61</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_61"></span><span class="anchor" id="line-61"></span></span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_62">  62</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_62"></span><span class="anchor" id="line-62"></span>    <span class="Comment">#update TARGET_TYPE and lowercase target_type (annoying their is a lowercase version). </span></span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_63">  63</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_63"></span><span class="anchor" id="line-63"></span>    <span class="ID">in_str</span>.<span class="ID">append</span>(<span class="String">"""</span><span class="String">Moon_2000</span><span class="String">"""</span>)</span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_64">  64</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_64"></span><span class="anchor" id="line-64"></span>    <span class="ID">re_str</span>.<span class="ID">append</span>(<span class="String">"""</span><span class="String">Moon</span><span class="String">"""</span>)</span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_65">  65</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_65"></span><span class="anchor" id="line-65"></span>    <span class="Comment">#part 2 of the replacement</span></span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_66">  66</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_66"></span><span class="anchor" id="line-66"></span>    <span class="ID">in_str</span>.<span class="ID">append</span>(<span class="String">"""</span><span class="String">$</span><span class="String">{TARGET_TYPE}</span><span class="String">"""</span>)</span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_67">  67</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_67"></span><span class="anchor" id="line-67"></span>    <span class="ID">re_str</span>.<span class="ID">append</span>(<span class="String">"""</span><span class="String">Satellite</span><span class="String">"""</span>)</span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_68">  68</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_68"></span><span class="anchor" id="line-68"></span>    <span class="Comment">#part 3 of the replacement, lower case</span></span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_69">  69</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_69"></span><span class="anchor" id="line-69"></span>    <span class="ID">in_str</span>.<span class="ID">append</span>(<span class="String">"""</span><span class="String">moon_2000</span><span class="String">"""</span>)</span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_70">  70</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_70"></span><span class="anchor" id="line-70"></span>    <span class="ID">re_str</span>.<span class="ID">append</span>(<span class="String">"""</span><span class="String">earth.moon</span><span class="String">"""</span>)</span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_71">  71</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_71"></span><span class="anchor" id="line-71"></span>    <span class="Comment"># part 4 lower case</span></span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_72">  72</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_72"></span><span class="anchor" id="line-72"></span>    <span class="ID">in_str</span>.<span class="ID">append</span>(<span class="String">"""</span><span class="String">$</span><span class="String">{target_type}</span><span class="String">"""</span>)</span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_73">  73</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_73"></span><span class="anchor" id="line-73"></span>    <span class="ID">re_str</span>.<span class="ID">append</span>(<span class="String">"""</span><span class="String">satellite</span><span class="String">"""</span>)</span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_74">  74</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_74"></span><span class="anchor" id="line-74"></span></span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_75">  75</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_75"></span><span class="anchor" id="line-75"></span>    <span class="Comment">#actually run the findReplace fundtion passing the arrays</span></span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_76">  76</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_76"></span><span class="anchor" id="line-76"></span>    <span class="ID">findReplace</span>(<span class="String">"</span><span class="String">.</span><span class="String">"</span>,<span class="ID">in_str</span>,<span class="ID">re_str</span>,<span class="String">"</span><span class="String">*.xml</span><span class="String">"</span>)</span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_77">  77</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_77"></span><span class="anchor" id="line-77"></span></span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_78">  78</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_78"></span><span class="anchor" id="line-78"></span><span class="ResWord">if</span> <span class="ID">__name__</span> == <span class="String">"</span><span class="String">__main__</span><span class="String">"</span>:</span>
<span class="line"><span class="LineNumber"><a href="#CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_79">  79</a> </span><span class="LineAnchor" id="CA-03a18c83c40ec43c44cd7b33516d2e5094648c26_79"></span><span class="anchor" id="line-79"></span>    <span class="ID">main</span>()</span>
</pre></div></div><h2>Attached Files</h2>To refer to attachments on a page, use <strong><tt>attachment:filename</tt></strong>,  as shown below in the list of files.  Do <strong>NOT</strong> use the URL of the <tt>[get]</tt> link,  since this is subject to change and can break easily.<script>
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

