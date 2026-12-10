#!/usr/bin/perl
#system_info.cgi Presents general information about the specified system
#Copyright (C) 1999 by John J. Welch
#This program is free software; you can redistribute it and/or
#modify it under the terms of version 2 of the the GNU General Public
#License as published by the Free Software Foundation.  This program is
#distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY;
#without even the implied warranty of MERCHANTABILITY or FITNESS FOR A
#PARTICULAR PURPOSE.  See the GNU General Public License for more details.
#The GNU General Public license can be obtained from the Free Software
#Foundation, Inc., 59 Temple Place - Suite 330, Boston, MA 02111-1307,
#USA.

#Load subroutine libaries
push @INC,"/usr/u/k/kontakt/public-web/cgi-bin";
require("cgi-lib.pl");

&ReadParse(*input);

print &PrintHeader;
print <<EOTHTML;
<html>
<head>
</head>
<body>

<STYLE TYPE="text/css">
<!--
td {color:blue;font-size:8pt;font-family:sans-serif;}
 -->
</STYLE>

<form name=find_neighbor method=post
action=http://www.io.com/~kontakt/cgi-bin/find_systems.cgi
 target=mid_right scrolling=auto>
<input type=hidden name=base value='$input{'system'}'>
<table cellspacing=0 cellpadding=0 width=100%>
<tr><td colspan=2><B>FIND NEIGHBOR</B></td></tr>
<tr><td>BY SPECTRUM</td>
<td><select name=spectrum>
	<option value=ANY>ANY
	<option value=O>O
	<option value=B>B
	<option value=A>A
	<option value=F>F
	<option value=G>G
	<option value=K>K
	<option value=M>M
	<option value=N>N
	<option value=C>C
	<option value=P>P
	<option value=R>R
	<option value=J>J
	<option value=d>d
	</select>
	</td></tr>
<tr><td>BY MASS</td>
	<td><input type=text name=mass_lo size=3>
		 TO <input type=text name=mass_hi size=3>
		 SOLAR MASSES</td></tr>
<tr><td colspan=2>WITHIN <input type=text name=radius size=3 value=10>
LIGHTYEARS</td></tr>
<tr><td colspan=2 align=right><BR>
<input type=submit name=submit_find value='BEGIN SEARCH'></td>
</table>

</form>
</body>
</html>
EOTHTML

1;
