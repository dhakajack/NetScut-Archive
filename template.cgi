#!/usr/local/bin/perl -w
#Returns the contents of a file in HTML format 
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
require "cgi-lib.pl";

#Parse the CGI information
&ReadParse(*input);

#Generate HTML
print &PrintHeader;
print "<HTML><BODY><h1>Listing of program $input{'programname'}</H1>
<P>
<code>";

$_ =  $input{'$programname'};
if ( /([;<>\*\|'&\$!#\(\)\[\]\{\}:'"])/)
{print "There was an error accessing the file.<B>";}
else
{system "cat",$_;}

print "</code>
<table>
<tr>
<td BGCOLOR="#FFCCCC"><a href="source.html">NetScut Source
Code</a></td>
</tr>

<tr>
<td BGCOLOR="#CCFFFF"><a href="../net_scut.html">Net Scut Home</a></td>
</tr>
</table>

<hr>Please direct all comments to: <i><a
href="mailto:welchjj@gucfm.georgetown.edu">Jack
Welch, M.D., Ph.D.</a></i>
<br>Last modification: June 24, 1999</ol>

</body>
</html>"
