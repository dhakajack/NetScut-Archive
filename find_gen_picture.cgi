#!/usr/local/bin/perl
#find_gen_picture find picture and text according to search parameters
#Copyright (C) 2000 by John J. Welch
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
require("cgi-lib.pl");

#Date Structures
package Entry;
sub new
{
          my $type = shift;
          my @params = @_;
          my $self = {};
          $self->{'filespec'}   = $params[0];
     	  $self->{'description'} = $params[1];
          bless $self, $type;
}

package main;
#Read the picture database and list entries fitting chosen criteria
sub CompileList
{
  $index=0;
  open (INFILE, "gen_pix.rc");
  while (<INFILE>)
  {
    if (substr($_,0,1) eq '#'){next;}
    chop;
    my (@one_line) = split /:/;
    $one_entry = new Entry($one_line[0],$one_line[1]);
    if (!(grep /$input{'keyword'}/, $one_line[1])){next;}
    $results[$index++] = $one_entry;
  }
  close(INFILE);
  return();
}


sub DisplayList()
{
print &PrintHeader;
print "<HEAD></HEAD><BODY>
<STYLE TYPE='text/css'>
<!--
td {color:blue;font-size:8pt;font-family:sans-serif;}
 -->
</STYLE>
<TABLE width=100%>";
print "<TR><TD><B>",
($#results==-1?"NO":$#results+1),
($#results<1?" RESULT":" RESULTS"),
" FOUND</B></TD></TR>";
print "<TR><TD><HR></TD></TR>";
foreach $entry (@results)
  {
   $entry->{'description'} =~ s(<term>)(<a href="http://www.nlm.nih.gov/omim/");
   $entry->{'description'} =~ s(</term>)(</a>);
   print "<TR><TD>$entry->{'description'}</TD></TR>\n";
   }
print "</TABLE></BODY></HTML>";
return();
}

#main
&ReadParse(*input);
&CompileList();
&DisplayList();
