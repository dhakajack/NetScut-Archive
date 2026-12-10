#!/usr/local/bin/perl

#respigam.cgi: computes an infusion protocol for respigam for peds pts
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

#Load subroutine libraries
require ("cgi-lib.pl");
require ("peds.pl");
require ("temporal.pl");

#Parse the CGI information
&ReadParse(*input);

#Calculations


#General HTML response
print &PrintHeader;
print <<"ENDPRINT";
<HTML>
<HEAD>
   <META HTTP-EQUIV="Content-Type" CONTENT="text/html; charset=iso-8859-1">
   <META NAME="Author" CONTENT="John J. Welch">
   <TITLE>Respigam Infusion Protocol</TITLE>
</HEAD>
<BODY>
ENDPRINT
print "<H1>Respigam Infusion Orders</H1>
These are infusion recommendations for ",
$input{'agenumber'}," ",
$input{'ageunits'}," ",
"old patient with a current weight of ",
$input{'weight'}," kg.&nbsp;&nbsp; RSV-immune IgG (50 mg/mL stock)&nbsp;
is to be administered intravenously for a total dose of 750 mg/kg.&nbsp;
The total amount of Respigam to be administered is ",$input{'weight'}*750, 
" mg, in a total volume of ",$input{'weight'}*15," mL.
<P>Infusion Protocol:
<BR>&nbsp;
<TABLE BORDER >
<TR>
<TD>Time (hh:mm)</TD>

<TD>Infusion Rate (mL/hour)</TD>

<TD>Infusion Rate (mL/kg/hour)</TD>
</TR>

<TR>
<TD>00:00-00:20</TD>

<TD>";
printf("%.1f",$input{'weight'}*1.5);
print "</TD>

<TD>1.5</TD>
</TR>

<TR>
<TD>00:20-00:40</TD>

<TD>";
printf("%.1f",$input{'weight'}*3);
print "</TD>

<TD>3.0</TD>
</TR>

<TR>
<TD>00:40-02:55";
print "</TD><TD>";
printf("%.1f",$input{'weight'}*6); 
print "
</TD>
<TD>6.0</TD>
</TR>
</TABLE>

<BR>Monitoring:

<P>1.&nbsp; Continuous cardiorespiratory monitor and pulse oximetry
<BR>2.&nbsp; Record HR, RR, O<sub>2</sub> saturation prior to infusion.
<BR>3.&nbsp; Assess vital signs at 15 minutes, 30 minutes, 1 hour, and
then hourly if stable.
<BR>4.&nbsp; Assess vitals half an hour after completion of infusion.
<BR>5.&nbsp; Determine axillary temperature preinfusion, at 2 hours, and
half an hour after completion of infusion.
<BR>6.&nbsp; Slow infusion to 1.5 cc/kg/hour (";
printf("%.1f",$input{'weight'}*1.5);
print "
 cc/hour) and call M.D. if:
<UL>
<UL>
<LI>
oxygen saturation &lt; 95%</LI>

<LI>
heart rate or respiratory rate are elevated more than 20% above baseline</LI>
</UL>
</UL>
<P>7.&nbsp; Patient may be discharged if there were no complications and
vital signs are stable half an hour after completion of infusion.
<P>";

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
