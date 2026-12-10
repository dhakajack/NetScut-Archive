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

#define directories and files
$GENPIXDIR="/data5/www/welchjj/netscut/genetics/genpix";
$BASE="http://gucfm.georgetown.edu/welchjj/netscut/genetics/genpix/";
$GENPIXRC="gen_pix.rc";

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
 if($input{'keyword'})
 {
  $index=0;
  open (INFILE, $GENPIXRC);
  while (<INFILE>)
  {
    if (substr($_,0,1) eq '#'){next;}
    chop;
    my (@one_line) = split /:/;
    $one_entry = new Entry($one_line[0],$one_line[1]);
    if (!($one_line[1] =~ /$input{'keyword'}/i)){next;}
    $results[$index++] = $one_entry;
  }
  close(INFILE);
 } 
 return();
}


sub DisplayList
{
print &PrintHeader;
print "
<HTML>
<HEAD><BASE href=$BASE></HEAD>
<BODY>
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
   print "<TR><TD>";
   $picturename = $entry->{'filespec'}.".jpg";
   $textname = $entry->{'filespec'}.".html";

   foreach $filename (@allfiles)
      {
      if ($filename eq $picturename)
      	{print "<a href=$picturename target=displaybox><img src='../manhead.jpg' alt='[picture]' border=0></a>\n";
      	 last;
      	}
      } 	
      
   foreach $filename (@allfiles)
      {
      if ($filename eq $textname)
      	{print "<a href=$textname target=displaybox><img src='../book.jpg' alt='[comment]' border=0></a>\n";
      	 last;
      	}
      } 	  

   $entry->{'description'} =~ s[<term>(.*?)</term>][<a href=http://www.ncbi.nlm.nih.gov/htbin-post/Omim/getmim/?search=$1 target=displaybox>$1</a>]g;
   print "$entry->{'description'}</TD></TR>\n";
   }
print "</TABLE></BODY></HTML>";
return();
}

sub ScanGenPix
{
opendir INDIR,$GENPIXDIR or die "Can't find the directory!  Ack!  Ack!";
@allfiles=grep !/^\.\.?$/,readdir INDIR;
return();
}

#main
&ReadParse(*input);
&ScanGenPix();
&CompileList();
&DisplayList();