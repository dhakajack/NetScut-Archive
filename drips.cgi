#!/usr/local/bin/perl

#code_meds.cgi: computes pediatric emergency medication doses & drip rates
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
require ("code_meds.pl");

#Parse the CGI information
&ReadParse(*input);

$weight = $input{'weight'};

#Generate HTML
print &PrintHeader;
print "<HTML><BODY>";

print "Drip medications for pediatric patient with weight
of".&TrimZero($weight)."kilograms<BR>";
print "</TABLE>";

&DripCodeMeds($weight,$ageindays);
print "<P>";
&ReportHeader;
if ($input{'preparedby'})
  {print "<center>Prepared by $input{'preparedby'}</center>";}
print <<"ENDPRINT";
<TABLE>
<TR>
<TD BGCOLOR="#CCFFFF"><A HREF=
"http://gucfm.georgetown.edu/welchjj/netscut/net_scut.html">
Net Scut</A></TD>
</TR>
</TABLE>
<HR>Please direct all comments to: <I><A
HREF="mailto:welchj1\@ggeorgetown.edu">Jack
Welch, M.D., Ph.D.</A></I>
<BR>Last modification: November 5, 2001
</BODY>
</HTML>
ENDPRINT
