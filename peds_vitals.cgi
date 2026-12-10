#!/usr/local/bin/perl

#peds_vitals.cgi: Computes the range of normal vital signs for peds pts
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
require ("cgi-lib.pl");
require ("peds.pl");
require ("temporal.pl");

#Parse the CGI information
&ReadParse(*input);

#Generate HTML
print &PrintHeader;
print "<HTML><BODY>";
print "<H2>Vital Parameters For a ",$input{'agenumber'},"
",$input{'ageunits'}," patient:</h2><p>";

&Warnings($input{'ageunits'},$input{'agenumber'}); 

print <<"ENDPRINT";
<BR>&nbsp;
<TABLE>
<TR>
<TD BGCOLOR="#FFCCCC"><A HREF=
"../netscut/general_pediatrics/peds.html">
General Pediatrics</A></TD>
</TR>
<TR>
<TD BGCOLOR="#CCFFFF"><A HREF=
"../netscut/net_scut.html">
Net Scut Home</A></TD>
</TR>
</TABLE>

<hr>Please direct all comments to: <i>jack [-at symbol-] ri.org</i>
<BR>Last modification: November 5, 2001
</BODY>
</HTML>
ENDPRINT
