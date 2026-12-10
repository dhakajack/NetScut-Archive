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

#dummies to hold what will later be CGI values:

&ReadParse(*input);

$link = $input{'system'};
$link =~ s/\+/%2B/g;
$link =~ s/ /+/g;

print &PrintHeader;
print "
<frameset rows=50%,* border=0>
	<frame src=system_data.cgi?system=$link name=system_info noresize frameborder=no>
	<frameset cols=10%,*,10% border=0>
		<frame src='blank.html' name=black_left noresize frameborder=no>
		<frameset rows=10%,*,10% border=0>
			<frame src='blank.html' name=black_upper noresize frameborder=no>
			<frame src=market_data.cgi?system=$link noresize
frameborder=no name=lowerwindow>
			<frame src='blank.html' name=black_lower noresize frameborder=no>
		</frameset>
		<frame src='blank.html' name=black_right noresize frameborder=no>
	</frameset>
</frameset>";
